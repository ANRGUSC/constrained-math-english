"""Exercise the Lean prefix codec on each review outline with its opaque payloads."""
import json
import re
from pathlib import Path
import subprocess
import tempfile
from inventory import inventory
from outline import reconstruct

def receipt(s):
    reconstruct(s)
    ops={'Both':'both','If':'implies','Equivalent':'iff','Either':'either'}
    binders={'For every':'every','There exists':'existsOne','Eventually':'eventually','Let':'localDef'}
    tokens=[]
    stack=[]
    for line in reversed(s.splitlines()):
        line=line.strip()
        if line in ops:
            tag='.connect .'+ops[line]
            tree=f'({tag} {stack.pop()} {stack.pop()})'
        else:
            name,payload=re.fullmatch(r'(.*?) «([^«»]+)»',line).groups()
            literal=json.dumps(payload,ensure_ascii=False)
            if name=='Assert':
                tag='.leaf '+literal
                tree=f'({tag})'
            else:
                tag='.bind .'+binders[name]+' '+literal
                tree=f'({tag} {stack.pop()})'
        tokens.append(tag)
        stack.append(tree)
    assert len(stack)==1
    return 'example : encode '+stack[0]+' = ['+', '.join(reversed(tokens))+'] := by rfl\n'

if __name__=='__main__':
    import sys
    rows=inventory(Path(sys.argv[1]),Path(sys.argv[2]))
    src=Path('RosettaMath/Outline.lean').read_text()+'\nopen RosettaMath.Outline\nset_option maxRecDepth 8192\n'
    tests=[receipt(t['outline']) for r in rows.values() for t in r['targets']]
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'Review.lean'
        path.write_text(src+''.join(tests))
        subprocess.run(['lake','env','lean',str(path)],check=True)
    print(len(tests),'structural encodings checked')
