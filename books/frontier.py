"""Reproducible checks on selected original theorem bodies from 20 more papers."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

from check import HERE, compile_all, dictionary, docs

MANIFEST = json.loads((HERE/'frontier.json').read_text())
PAPERS, TARGETS = MANIFEST['papers'], MANIFEST['targets']
TACTICS = 'Basic.Real.Basic Algebra.BigOperators.Ring.Finset Tactic.Ring Tactic.FieldSimp Tactic.Linarith Tactic.Positivity Tactic.NormNum Tactic.SplitIfs'
CHANGES = {
    'LiveInterval': ('Show b − a < 2 × B', 'Show b − a ≤ 2 × B'),
    'ErrorParameters': ('Assume e ≤ 1', 'Assume e < 1'),
    'MatrixColumn': ('Show sum(i,A(i,j) × A(i,j)) = 1', 'Show sum(i,A(i,j) × A(i,j)) = 2'),
    'MixtureTotal': ('= sum(i,asExtended(w(i)))', '= 2 × sum(i,asExtended(w(i)))'),
    'PolynomialAvoidance': ('Show 0 < degree(p)', 'Show 1 < degree(p)'),
    'DerivativeComposition': ('throughIndex(k,n,abs(nthDerivative(k,g,f(x)))', 'belowIndex(k,n,abs(nthDerivative(k,g,f(x)))'),
}
ALLOWED_AXIOMS = {'propext', 'Classical.choice', 'Quot.sound'}

def groups():
    result = defaultdict(list)
    for paper, spec in PAPERS.items():
        result[spec['group']].append(paper)
    return dict(result)

def source(root, paper):
    spec = PAPERS[paper]
    ns = spec['namespace']
    chunks = ['section', 'namespace '+ns, spec['preamble']]
    for part in spec['parts']:
        data = subprocess.check_output(['git', '--no-replace-objects', '-C', str(root/paper),
            'cat-file', 'blob', spec['commit']+':'+part['path']], text=True)
        text = '\n'.join(data.splitlines()[part['first']-1:part['last']])
        # A slice may finish with an unattached documentation comment.
        text = re.sub(r'\n/--(?:(?!-/)[\s\S])*-/\s*$', '', text)
        chunks.append(text)
    chunks.extend([spec['postamble'], 'end '+ns, 'end'])
    result = '\n'.join(chunks)+'\n'
    for patch in spec.get('compatibility',[]):
        if result.count(patch['before'])!=1:
            raise ValueError(f'Unexpected compatibility patch site in {paper}')
        result = result.replace(patch['before'],patch['after'])
    return result

def controls(tmp):
    original = docs('frontier')
    path = Path(tmp)/'mutations.cme'
    changed = {}
    for name,(before,after) in CHANGES.items():
        if original[name].count(before)!=1:
            raise ValueError(name)
        changed[name] = original[name].replace(before,after)
    path.write_text('\n\n'.join('# '+k+'\n'+v for k,v in changed.items())+'\n')
    return compile_all(tmp,{'frontier':path})

def replay_text(root, papers, programs, negative=None):
    imports = sorted(set(TACTICS.split()) | {m for p in papers for m in PAPERS[p]['imports']})
    chunks = ['module'] + ['public import Mathlib.'+m for m in imports] + ['public section']
    chunks.extend(source(root, p) for p in papers)
    if any(PAPERS[p]['group']=='measure' for p in papers):
        chunks.extend(['open MeasureTheory','open scoped ENNReal'])
    chunks.extend(['set_option autoImplicit false', 'universe u v w',
                  'def propositionOf {p : Prop} (_ : p) : Prop := p'])
    for name, target in TARGETS.items():
        if target['paper'] not in papers:
            continue
        levels = '.{'+target['levels']+'}' if target['levels'] else ''
        ref = target['target']
        chunks.extend([f'theorem match{name} : ({programs[name]}) = propositionOf (@{ref}{levels}) := by rfl',
                       f'#print axioms match{name}', f'#print axioms {ref}'])
        if negative and name in negative:
            chunks.extend([f'def altered{name} : Prop := {negative[name]}',
                           'example : True := by',
                           f'  fail_if_success have : altered{name}{levels} = propositionOf (@{ref}{levels}) := by rfl',
                           '  trivial'])
    return '\n'.join(chunks)+'\n'

def axiom_report(papers, log):
    expected = {n for name,t in TARGETS.items() if t['paper'] in papers
                for n in ('match'+name,t['target'])}
    if 'sorryAx' in log or 'uses `sorry`' in log:
        raise ValueError('Incomplete proof')
    found = {}
    for name, axioms in re.findall(r"'([^']+)' (?:depends on axioms:\s*\[([^\]]*)\]|does not depend on any axioms)",log):
        found[name] = set(re.split(r',\s*',axioms)) if axioms else set()
        if found[name]-ALLOWED_AXIOMS:
            raise ValueError((name,found[name]))
    if expected-set(found):
        raise ValueError(f'Missing reports: {expected-set(found)}')
    return {name:sorted(found[name]) for name in sorted(expected)}

def audit(papers, log):
    return len(axiom_report(papers,log))//2

def fetch(root, papers):
    for paper in papers:
        spec = PAPERS[paper]
        path = root/paper
        if not path.exists():
            path.mkdir(parents=True)
            subprocess.run(['git','-C',str(path),'init','-q'],check=True)
        subprocess.run(['git','-C',str(path),'fetch','--depth=1',
            'https://github.com/'+spec['repo']+'.git',spec['commit']],check=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--group',choices=groups())
    parser.add_argument('--paper',choices=PAPERS)
    parser.add_argument('--emit',type=Path,help='Save reproducible generated Lean files without running them')
    parser.add_argument('--receipt',type=Path,help='Write a content-bound receipt after all requested kernel checks pass')
    args = parser.parse_args()
    if args.emit and args.receipt:
        parser.error('--emit does not run the kernel and cannot produce a receipt')
    selected = ({args.paper:[args.paper]} if args.paper else
                {k:v for k,v in groups().items() if args.group is None or args.group==k})
    if args.fetch:
        fetch(args.root,[p for ps in selected.values() for p in ps])
    with tempfile.TemporaryDirectory() as tmp:
        start = time.monotonic()
        programs = compile_all(tmp, {'frontier':HERE/'frontier.cme'})
        if set(programs)!=set(TARGETS):
            raise ValueError('Missing or unexpected readings')
        negative = controls(tmp)
        receipt = {
            'lean_version':subprocess.check_output(['lean','--version'],text=True).strip(),
            'inputs':{p:sha256((HERE.parent/p).read_bytes()).hexdigest() for p in [
                'lean-toolchain','lake-manifest.json','RosettaMath/Book.lean','books/Main.lean',
                'books/reference.py','books/check.py','books/common.lex','books/engineering.lex',
                'books/frontier.lex','books/frontier.cme','books/frontier.json','books/frontier.py']},
            'groups':{},
        }
        for group,papers in selected.items():
            code = replay_text(args.root,papers,programs,negative)
            if args.emit:
                args.emit.mkdir(parents=True,exist_ok=True)
                (args.emit/(group+'.lean')).write_text(code)
                continue
            path = Path(tmp)/'Replay.lean'
            path.write_text(code)
            proc = subprocess.run(['lean','-j1','-s','32768','-DmaxHeartbeats=2000000',str(path)],
                                  capture_output=True,text=True)
            print(proc.stdout,proc.stderr,flush=True)
            proc.check_returncode()
            reports = axiom_report(papers,proc.stdout)
            count = len(reports)//2
            tests = [n for n in CHANGES if TARGETS[n]['paper'] in papers]
            receipt['groups'][group] = {
                'papers':papers,
                'matches':count,
                'replay_sha256':sha256(code.encode()).hexdigest(),
                'axioms':reports,
                'nondefinitional_controls':tests,
            }
            print(f'{group}: {count} matches, {len(papers)} papers, {len(tests)} edited controls rejected by rfl',flush=True)
        if args.receipt:
            args.receipt.write_text(json.dumps(receipt,indent=2)+'\n')
        print(f'Elapsed {time.monotonic()-start:.1f}s',flush=True)

if __name__ == '__main__':
    main()
