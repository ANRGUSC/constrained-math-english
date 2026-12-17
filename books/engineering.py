"""Replay selected engineering proofs from trusted, pinned source checkouts."""
from pathlib import Path
import re, subprocess, sys
from check import HERE

FILES = {
    '2611.14756': ['DiscreteStability/'+n for n in ['Basic','Ascent','Stability','Basin']],
    '2611.10902': ['lean/BicLean/Everett'],
    '2611.18220': ['Lean code/'+n for n in ['Tutorial','Identification','Template']],
    '2605.14610': ['Lean/PATP/'+n for n in ['Param','ExponentSeparation','Entropy','G2Algebra']],
    '2611.18455': ['Lean_Code/SamplingVariance'],
    '2611.05243': ['AltOMD/Regret/Regret'],
    '2611.09615': ['TraceSqrt/Defs','TraceSqrt/Search/ScalarPotential'],
}
PINS = {i:(repo,sha) for i,repo,sha in (line.split() for line in (HERE/'engineering.lock').read_text().splitlines())}
IMPORTS = {
    '2611.14756': 'Analysis.Calculus.Deriv.MeanValue Analysis.Calculus.Deriv.Pow Analysis.InnerProductSpace.LinearMap Analysis.Normed.Module.FiniteDimension',
    '2611.10902': 'Basic.Real.Basic Algebra.Order.BigOperators.Group.Finset Algebra.BigOperators.Ring.Finset',
    '2611.18220': 'LinearAlgebra.Matrix.PosDef',
    '2605.14610': 'Analysis.SpecialFunctions.Pow.Real Analysis.SpecialFunctions.Log.Basic',
    '2611.18455': 'Probability.Moments.Variance Tactic.FunProp',
    '2611.05243': 'Analysis.SpecialFunctions.Log.Base Tactic.GCongr',
    '2611.09615': 'Basic.Real.Basic',
}
TACTICS = 'Tactic.Ring Tactic.FieldSimp Tactic.Linarith Tactic.Positivity Tactic.NormNum'

def base(root, selected):
    chunks=['import Mathlib.'+i for i in (IMPORTS[selected]+' '+TACTICS).split()]
    for paper,files in FILES.items():
        if paper != selected: continue
        for path in files:
            src=subprocess.check_output(['git','--no-replace-objects','-C',str(Path(root)/paper),
                'cat-file','blob',PINS[paper][1]+':'+path+'.lean'],text=True)
            if path=='TraceSqrt/Defs':
                lines=src.splitlines()
                src='\n'.join(lines[38:46]+lines[50:54]+lines[201:224]+['end TraceSqrt'])
            chunks.extend(['section',re.sub('^import .*$', '',src,flags=re.M),'end'])
    return '\n'.join(chunks)+'\n'

PAPERS = dict(DiscreteStability='2611.14756', BIC='2611.10902',
              Tutorial='2611.18220', Identification='2611.18220', SysId='2611.18220',
              PATP='2605.14610', WMFKI='2611.18455', AltOMD='2611.05243', TraceSqrt='2611.09615')
TARGETS = dict(line.split() for line in (HERE/'engineering.targets').read_text().splitlines())

def targets(paper):
    return {k:v for k,v in TARGETS.items() if PAPERS[v.split('.')[0]]==paper}

# One well-typed change per project. Check rejection by the same reflexivity test.
CHANGES = {
    'UniformStability': ('k from n','k above n'),
    'Allocation': ('0 ≤ l','0 < l'),
    'ExactEstimator': ('Assume p ≠ 0\n',''),
    'ScaleInvariant': ('H + ln(c)','H − ln(c)'),
    'RefreshedVariance': (' / P\n',' / (P + 1)\n'),
    'ScheduledRegret': ('128','127'),
    'PotentialDecrease': ('r / 12','r / 11'),
}

def controls(tmp):
    from check import docs, compile_all
    path=Path(tmp)/'changes.cme'
    blocks=[]
    corpus=docs('engineering')
    for k,(before,after) in CHANGES.items():
        source=corpus[k]+'\n'
        if source.count(before)!=1:
            raise ValueError(k)
        blocks.append('# '+k+'\n'+source.replace(before,after).rstrip())
    path.write_text('\n\n'.join(blocks)+'\n')
    return compile_all(tmp,{'engineering':path})

def comparisons(paper,programs,negative=None):
    chunks=['set_option autoImplicit false', 'universe u v', 'def propositionOf {p : Prop} (_ : p) : Prop := p']
    for k,v in targets(paper).items():
        levels = '.{u,v}' if 'Type v}' in programs[k] else '.{u}' if 'Type u}' in programs[k] else ''
        chunks.extend([f'theorem match{k} : ({programs[k]}) = propositionOf (@{v}{levels}) := by rfl',
                       f'#print axioms match{k}',f'#print axioms {v}'])
        if negative and k in negative:
            chunks.extend([f'def altered{k} : Prop := {negative[k]}',
                           'example : True := by',
                           f'  fail_if_success have : altered{k}{levels} = propositionOf (@{v}{levels}) := by rfl',
                           '  trivial'])
    return '\n'.join(chunks)+'\n'

def audit(paper,output):
    if 'sorryAx' in output or "uses `sorry`" in output:
        raise ValueError('Incomplete proof')
    reports = re.findall(r"'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",output)
    found = set()
    for name,axioms in reports:
        if axioms and set(re.split(r',\s*',axioms.strip())) - {'propext','Classical.choice','Quot.sound'}:
            raise ValueError((name,axioms))
        found.add(name)
    expected={v for k,v in targets(paper).items()} | {'match'+k for k in targets(paper)}
    if expected-found:
        raise ValueError(f'Missing axiom reports: {expected-found}')

def fetch(root):
    for paper,(repo,sha) in PINS.items():
        path=root/paper
        if not path.exists():
            subprocess.run(['git','init','-q',str(path)],check=True)
        subprocess.run(['git','-C',str(path),'fetch','--depth=1','https://github.com/'+repo+'.git',sha],check=True)

def main():
    import argparse, tempfile
    from check import compile_all
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path,help='trusted local Git repositories by arXiv ID')
    parser.add_argument('--fetch',action='store_true',help='fetch revisions without checking out files')
    parser.add_argument('--paper',choices=FILES)
    args=parser.parse_args()
    if args.fetch:
        fetch(args.root)
    with tempfile.TemporaryDirectory() as d:
        programs=compile_all(d,{'engineering':HERE/'engineering.cme'})
        if list(programs)!=list(TARGETS) or len(set(TARGETS.values()))!=len(programs):
            raise ValueError('Each reading needs one distinct target')
        negative=controls(d)
        for paper in ([args.paper] if args.paper else FILES):
            path=Path(d)/'Replay.lean'
            path.write_text(base(args.root,paper)+comparisons(paper,programs,negative))
            proc=subprocess.run(['lean','-j1','-s','32768','-DmaxHeartbeats=2000000',str(path)],
                                capture_output=True,text=True)
            print(proc.stdout,proc.stderr,flush=True)
            proc.check_returncode()
            audit(paper,proc.stdout)
            print(paper,len(targets(paper)),'matches',flush=True)

if __name__=='__main__':
    main()
