"""Generate data-only phrase witnesses to avoid kernel re-tokenization of long inputs."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from research import witness

def certify(i, s, target):
    expr,canonical = witness(s)
    return f'''
def phrase{i} : RosettaMath.Phrase := {expr}
theorem valid{i} : phrase{i}.clean := (RosettaMath.clean_iff _).mp (by rfl)
theorem text{i} : RosettaMath.render phrase{i} = {json.dumps(canonical)} := by rfl
theorem target{i} : meaning phrase{i} = some ({target}) := by rfl
theorem reading{i} : Exact {json.dumps(canonical)} ({target}) :=
  ⟨phrase{i}, valid{i}, text{i}, target{i}⟩
#print axioms reading{i}
'''

def clause(i, names, s, target):
    expr,canonical = witness(s)
    binders,body = target.removeprefix('∀ ').split(', ',1)
    if not binders.startswith('('):
        binders='('+binders+')'
    sorts={'real':'real','function':'fn','law':'law','sequence':'seq','set':'region'}
    args=[]
    for token in names.split():
        name,_,sort=token.partition(':')
        args.append(f'("{name}", .{sorts[sort or "real"]} (fun _ => {name}))')
    return f'''
def phrase{i} : RosettaMath.Phrase := {expr}
theorem reading{i} {binders} :
    Clause [{", ".join(args)}] {json.dumps(canonical)} ({body}) :=
  ⟨phrase{i}, (RosettaMath.clean_iff _).mp (by rfl), by rfl, by rfl⟩
#print axioms reading{i}
'''
