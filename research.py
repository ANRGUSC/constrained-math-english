"""Untrusted proposal generator. The Lean readExact arguments enforce validity."""
import json
import re

def witness(s):
    if not re.fullmatch('[A-Za-z0-9 ()]+',s):
        raise ValueError('Unexpected character')
    tokens = re.findall(r'[()]|[A-Za-z0-9]+',s)
    stack = [[]]
    for tok in tokens:
        if tok == '(':
            stack.append([])
        elif tok == ')':
            if len(stack)==1:
                raise ValueError('Unexpected close')
            items = stack.pop()
            stack[-1].append('.group '+tree(items))
        else:
            stack[-1].append('.word '+json.dumps(tok))
    if len(stack)!=1:
        raise ValueError('Missing close')
    return tree(stack[0]),'( '+' '.join(tokens)+' )'

def tree(items):
    t='.stop'
    for a in reversed(items):
        t=f'({a} {t})'
    return t

def exact_target(text):
    ast, canonical = witness(text)
    return f'RosettaMath.Research.readExact {json.dumps(canonical)} {ast} (by rfl) (by rfl) (by rfl)'

def program(text):
    ast, canonical = witness(text)
    return f"""import RosettaMath.Receipt
set_option maxHeartbeats 8000000
set_option maxRecDepth 32000
def target : Prop := {exact_target(text)}
theorem reading : RosettaMath.Research.Exact {json.dumps(canonical)} target :=
  RosettaMath.Research.receipt {json.dumps(canonical)} {ast} (by rfl) (by rfl) (by rfl)
#print axioms reading
"""

if __name__=='__main__':
    import argparse
    from pathlib import Path
    from verify import run
    ap=argparse.ArgumentParser()
    ap.add_argument('text')
    ap.add_argument('--save',type=Path)
    args=ap.parse_args()
    code=program(args.text)
    run(code)
    if args.save:
        with args.save.open('x') as f: f.write(code)
    print('Checked canonical reading only:',witness(args.text)[1])
