from cases import cases
from witness import clause,certify
import subprocess, tempfile
from pathlib import Path

header="""import RosettaMath.Research
open RosettaMath.Research
open RosettaMath (Law MapR expectation)
set_option maxHeartbeats 8000000
set_option maxRecDepth 32000
noncomputable section
"""
def check(s):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/'Replay.lean'
        p.write_text(s)
        r=subprocess.run(['lake','env','lean','-s','65536',str(p)], capture_output=True,text=True)
        print(r.stdout, r.stderr,flush=True)
        assert r.returncode==0 and 'sorryAx' not in r.stdout

if __name__=='__main__':
    src=header
    for i,(k,(_,names,text,lean,note)) in enumerate(cases.items()):
        print(i,k,flush=True)
        src+=clause(i,names,text,lean)
    check(src)

def complete():
    from cases import balance
    import json
    path=Path(__file__).parent
    radius=(path/'radius.inc').read_text()
    return radius+(path/'balance.inc').read_text()+certify('Radius',json.loads(radius.split('radiusText := ')[1].splitlines()[0]),'Statement')+certify('Balance',balance(),'Marginal.expanded')+'\n#print axioms Marginal.bridge\n#print axioms exact_unique\n'

if __name__ == '__main__':
    from research import program
    from context import radiusText
    check(complete())
    check(program(radiusText()))
    for text in ['(a equals a', '(a equals a))', 'True "#eval']:
        try:
            program(text)
        except ValueError:
            continue
        raise AssertionError(text)
    negatives=[
        'For every real x (Let x be 1 (x equals x))',
        'Let x be x (x equals 0)',
        'For every real x (Let y be 0 (For every real y (x equals y)))',
        'Let nonnegatives be 0 (1 equals 0)',
        'For every real x ((log of y) equals x)',
        'For every law P ((derivative of P at 0) equals 0)',
        'For every real x (x has liminf at least 0)',
        'For every real x ((Map x to x) equals x)',
    ]
    from witness import witness
    src=header
    for text in negatives:
        tree,_=witness(text)
        src+=f'example : meaning {tree} = none := by rfl\n'
    src+="""
example : check "For every real x ((square of x) equals (x times x))" =
  some (∀ x : ℝ, x^2 = x*x) := by rfl
example : check "For every set S (For every real x ((x is in (complement of S)) iff (not (x is in S))))" =
  some (∀ (S : RosettaMath.Region) (x : ℝ), (¬ S x) ↔ ¬ S x) := by rfl
#print axioms clause_unique
#print axioms unique
"""
    check(src)

    # A tiny positive reading followed by edits to each independent link.
    good=program('For every real x (x is below 1)')
    check(good)
    for edit in [good.replace('below','above',1),
                 good.replace('.word "below"', '.word "in"'),
                 good.replace('.word "x"', '.word "y"',1)]:
        if edit==good: raise AssertionError('No mutation applied')
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'Tamper.lean'
            p.write_text(edit)
            r=subprocess.run(['lake','env','lean',str(p)],text=True,capture_output=True)
            if r.returncode==0 or 'error:' not in r.stdout or 'rfl' not in r.stdout:
                raise AssertionError(r.stdout+r.stderr)
    print('Three altered receipts rejected.')
