"""Re-elaborate pinned statement dependencies in a shared environment. Never edit either checkout."""
import json
import re
from pathlib import Path
import subprocess
import sys

def combine(root, paths):
    bodies={}
    imports=set()
    def visit(p):
        if p in bodies: return
        s=p.read_text()
        for m in re.findall(r'^import (\S+)',s,re.M):
            if m.startswith('Mathlib'):
                imports.add(m)
            else:
                visit(root/(m.replace('.','/')+'.lean'))
        bodies[p]=re.sub(r'^import .*$', '',s,flags=re.M)
    for p in paths:visit(root/p)
    return 'import RosettaMath.Research\n'+''.join('import '+m+'\n' for m in sorted(imports))+''.join(
        f'\n-- {p.relative_to(root)}\nsection\n{s}\nend\n' for p,s in bodies.items())

def tina(r):
    return combine(r/'papers/arxiv-v3/lean',[f'TinaV2/Statements/C{i}.lean' for i in
        '01 02 03 07 07b 08 10 12 15 16 18 19 19b'.split()])

def markov(r):
    return combine(r/'lean',[Path(v['lean']).relative_to('lean') for v in
        json.loads((r/'project.json').read_text())['work'].values()]).replace(
            '(Z_continuous i).comp (continuous_const.prodMk continuous_id)',
            '(Z_continuous i).comp (f := fun v : Class → ℝ => (u, v)) (continuous_const.prodMk continuous_id)')

if __name__=='__main__':
    print((tina if sys.argv[1]=='tina' else markov)(Path(sys.argv[2])))
