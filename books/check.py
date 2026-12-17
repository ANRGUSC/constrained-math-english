"""Compile controlled texts without consulting the atlas. Replay uses trusted pinned modules."""
import argparse
from reference import translate
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0,str(ROOT/'papers'))
from inventory import inventory, MNAME
from replay import tina,markov

def docs(which,path=None):
    out={}
    for segment in (path or HERE/(which+'.cme')).read_text().rstrip('\n').split('\n\n'):
        tag,body=segment.split('\n',1)
        assert re.fullmatch('# [A-Za-z0-9]+',tag) and tag[2:] not in out
        out[tag[2:]]=body
    return out

def dictionary(which):
    result={}
    for name in (('common','engineering','frontier',which) if which=='research50' else ('common','engineering',which) if which=='frontier' else ('common',which)):
        for line in (HERE/(name+'.lex')).read_text().splitlines():
            key,value=line.split('\t' if line.startswith('@') else ' ',1)
            if key in result or 'Statement' in value or 'PaperPoint' in value:
                raise ValueError(key)
            result[key]=value
    return result

def compile_all(tmp,inputs=None):
    """Use only the source books and a fixed vocabulary. No access to target expressions."""
    if not __debug__:
        raise RuntimeError('Use Python without -O')
    tmp=Path(tmp)
    driver=tmp/'Check.lean'
    driver.write_text((ROOT/'RosettaMath/Book.lean').read_text()+(HERE/'Main.lean').read_text())
    out={}
    args=[]
    if inputs is None:
        inputs={p:HERE/(p+'.cme') for p in ('tina','markov')}
    readings={paper:docs(paper,path) for paper,path in inputs.items()}
    for paper,path in inputs.items():
        lex=tmp/(paper+'.tsv')
        lex.write_text(''.join(k+'\t'+v+'\n' for k,v in dictionary(paper).items()))
        args.extend([str(lex),str(path)])
    proc=subprocess.run(['lean','-j2','--run',str(driver),*args],text=True,capture_output=True)
    if proc.returncode or 'sorryAx' in proc.stdout or 'CME.unique' not in proc.stdout:
        raise RuntimeError(proc.stderr+'\n'+'\n'.join(l for l in proc.stdout.splitlines() if not l.startswith('# ')))
    for line in proc.stdout.splitlines():
        if line.startswith('# '):
            k,v=line[2:].split('\t')
            assert k not in out
            out[k]=v
        else: print(line)
    assert list(out)==[k for group in readings.values() for k in group]
    for paper in readings:
        for k,body in readings[paper].items():
            if out[k]!=translate(body,dictionary(paper)):
                raise ValueError(f'Divergent translations of {k}')
    return out

def key(symbol):
    return symbol.split('.')[1] if symbol.startswith('TinaV2.') else symbol.split('.')[-1].removesuffix('Statement')

def replay(which,compiled,rows):
    # Wrapper conjunctions use the translations of BOTH components, never the locked operands.
    out=['set_option maxRecDepth 10000','set_option maxHeartbeats 4000000','noncomputable section']
    modules={}
    for r in rows.values():
        if (r['paper']==MNAME)!=(which=='markov'):continue
        for t in r['targets']:
            modules[key(t['name'])]=t['name']
    names=set(docs(which))
    assert names-{'DispersionConjecture'}==set(modules)-{'ThreeFull','FourFull'}
    if which=='markov':
        modules['DispersionConjecture']='BlockHierarchy.VarianceLimit.DispersionConjecture'
    for k in sorted(modules,key=lambda k:k.endswith('Full')):
        ns,name=modules[k].rsplit('.',1)
        out.append('namespace '+ns)
        if which=='tina':
            out.append('open MeasureTheory ProbabilityTheory Matrix Real Set Filter Topology Asymptotics')
        else:
            out.append('open Filter Topology Asymptotics')
            if ns.endswith('VarianceLimit'):out.append('open BlockHierarchy.Cut')
            if ns.endswith('Four'):out.append('open Set WaterClasses')
            if ns=='BlockHierarchy':out.append('open PairChannel')
        if k.endswith('Full'):
            n=k[:-4]
            expr=f'BlockHierarchy.{n}.book{n}Symbol ∧ book{n}Display'
        else: expr=compiled[k]
        out.append(f'def book{k} : Prop := {expr}')
        if k!='DispersionConjecture':
            out.append(f'theorem match{k} : book{k} = {name} := by rfl\n#print axioms match{k}')
        else:
            out.append('#print axioms bookDispersionConjecture')
        out.append('end '+ns)
    return '\n'.join(out)+'\n'

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--tina',type=Path,default=ROOT.parent/'TINA')
    parser.add_argument('--markov',type=Path,default=ROOT.parent/MNAME)
    parser.add_argument('--check',choices=['tina','markov','both'])
    parser.add_argument('--export',type=Path)
    parser.add_argument('--document',type=Path,help='Compile a separate book, without replay')
    parser.add_argument('--profile',choices=['tina','markov','engineering','frontier','research50'])
    opts=parser.parse_args()
    if bool(opts.document)!=bool(opts.profile) or (opts.document and (opts.check or opts.export)):
        parser.error('Use --document and --profile together, without --check or --export')
    with tempfile.TemporaryDirectory() as folder:
        tmp=Path(folder)
        if opts.document:
            for k,target in compile_all(tmp,{opts.profile:opts.document}).items():
                print(k,target,sep='\t')
            return
        programs=compile_all(tmp)
        print('Compiled',len(programs),'sections',flush=True)
        if not (opts.check or opts.export):return
        rows=inventory(opts.tina,opts.markov)
        for name,source,root in [('tina',tina,opts.tina),('markov',markov,opts.markov)]:
            suffix=replay(name,programs,rows)
            if opts.export:
                opts.export.mkdir(exist_ok=True,parents=True)
                (opts.export/(name+'.lean')).write_text(suffix)
            if opts.check not in (name,'both'):continue
            code=tmp/'Replay.lean'
            code.write_text(source(root)+suffix)
            p=subprocess.run(['lean','-j1','-s','32768','-DmaxHeartbeats=2000000',str(code)],text=True,capture_output=True)
            log=p.stdout+p.stderr
            receipts=[l for l in log.splitlines() if '.match' in l and 'axioms' in l]
            expected={'match'+key(t['name']) for r in rows.values()
                      if (r['paper']==MNAME)==(name=='markov') for t in r['targets']}
            actual={line.split("'")[1].split('.')[-1] for line in receipts if line.startswith("'")}
            if p.returncode or 'sorryAx' in log or 'declaration uses' in log or actual!=expected:
                raise RuntimeError(log)
            print(*receipts,sep='\n')
            print('Verified',name,len(receipts),'targets',flush=True)
if __name__=='__main__': main()
