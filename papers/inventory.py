"""Frozen development set. Reproduce all source bindings from clean local checkouts."""
import json, re, hashlib, subprocess
from pathlib import Path
from cases import cases
from outline import extract, reconstruct
from context import records

TINA='fb39d6f615e823e8fa8d620932bdaad3f6a18ab7'
MARKOV='43e9c0b1556e4fee4560b6154cd3cd470ec18f9f'
TNAME='TINA'
MNAME='markov-block-hierarchy-proof-atlas'
FULL={'thm:marginal_balance':['C15'],'prop:generic_exponential_radius':['C16']}
MAPPED={'cor:positive':['Positive'],'prop:converse':['Lower']}
def inventory(t,m):
    for root,rev in [(t,TINA),(m,MARKOV)]:
        if subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()!=rev:
            raise ValueError(f'Expected {root} at {rev}')
        subprocess.run(['git','diff','--quiet','HEAD'],cwd=root,check=True)
    work=json.loads((m/'project.json').read_text())['work']
    rows={}
    for root,paths in [(t,(t/'submissions/arxiv-v3').glob('*.tex')),(m,(m/'paper').glob('*.tex'))]:
        for path in sorted(paths):
            tex=path.read_text()
            for match in re.finditer(r'\\begin\{(theorem|lemma|proposition|corollary|conjecture)\}.*?\\end\{\1\}',tex,re.S):
                block=match[0]
                label=re.search(r'\\label\{(.*?)\}',block)[1]
                keys=[]
                if root==t:
                    keys=FULL.get(label) or ['C'+k for k in cases[label][0].split()]
                    targets=[(f'papers/arxiv-v3/lean/TinaV2/Statements/{k}.lean',f'TinaV2.{k}.Statement') for k in keys]
                else:
                    keys=MAPPED.get(label,[])
                    targets=[(work[label]['lean'],work[label]['closure']['expected'])] if label in work else []
                    if label in ('thm:three','thm:four'):
                        k=label.split(':')[1].title()
                        targets.extend([(f'lean/BlockHierarchy/{k}/PaperStatement.lean',f'BlockHierarchy.{k}.{k}SymbolStatement'),
                                        ('lean/BlockHierarchy/PairVariance/Statement.lean',f'BlockHierarchy.PairVariance.{k}DisplayStatement')])
                assert label not in rows
                rows[label]=dict(paper=TNAME if root==t else MNAME,source=str(path.relative_to(root)),
                    line=tex[:match.start()].count('\n')+1,sha256=hashlib.sha256(block.encode()).hexdigest(),
                    contexts=[k for k in keys if k in records],targets=[])
                if label in FULL:
                    passage=''.join(tex.splitlines(keepends=True)[697:708])
                    assert r'Assume $R_\infty>0$ throughout this section' in passage
                    rows[label]['section']=dict(first=698,last=708,sha256=hashlib.sha256(passage.encode()).hexdigest())
                for file,symbol in targets:
                    p=root/file
                    text=extract(p,symbol.split('.')[-1])
                    reconstruct(text)
                    rows[label]['targets'].append(dict(file=file,name=symbol,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),outline=text))
    assert set(rows)==set(cases)|set(FULL)
    return rows

def outlines(rows,paper):
    out=''
    for row in rows.values():
        if row['paper']!=paper: continue
        for target in row['targets']:
            ns,name=target['name'].rsplit('.',1)
            opens='open MeasureTheory ProbabilityTheory Matrix Real Set Filter Topology Asymptotics' if paper==TNAME else 'open Filter Topology'
            if name=="PersistentPairStatement": opens+="\nopen PairChannel"
            if ns.endswith('.VarianceLimit'): opens+='\nopen BlockHierarchy.Cut'
            if ns.endswith('.Four'): opens+='\nopen Set WaterClasses'
            out+=f"""
namespace {ns}
{opens}
theorem readBack{name} : {name} = ({reconstruct(target['outline'])}) := by rfl
#print axioms readBack{name}
end {ns}
"""
    return out
