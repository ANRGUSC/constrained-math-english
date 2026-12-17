"""Reversible review outlines of *trusted* Lean declarations. Never run with arbitrary input."""
import re

def top(s):
    depth=0
    for i,c in enumerate(s):
        if c in '([{⟨': depth+=1
        if c in ')]}⟩': depth-=1
        if depth<0: raise ValueError(s)
        if depth==0: yield i,c
    if depth: raise ValueError(s)

def flat(s):
    if any(x in s for x in ['«','»','--','/-','"','#',';']):
        raise ValueError(s)
    return ' '.join(s.split())

def outline(s,level=0):
    s=s.strip()
    points=list(top(s))
    if s.startswith('(') and points[0][0]==len(s)-1:
        return outline(s[1:-1],level)
    pre='  '*level
    def child(body):return outline(body,level+1)
    if s.startswith(('∀ ','∃ ','∀ᶠ ')):
        pos=next(i for i,c in points if c==',')
        word,rest=s[:pos].split(' ',1)
        tag={'∀':'For every','∃':'There exists','∀ᶠ':'Eventually'}[word]
        return pre+tag+' «'+flat(rest)+'»\n'+child(s[pos+1:])
    if s.startswith('let '):
        # Lean layout is significant. Only split single-line definitions.
        pos=next(i for i,c in points if c=='\n')
        return pre+'Let «'+flat(s[4:pos])+'»\n'+child(s[pos+1:])
    if s.startswith('fun '):
        return pre+'Assert «'+flat(s)+'»'
    stop=next((i for i,c in points if c in '∀∃' or s.startswith('let ',i) or s.startswith('fun ',i)),len(s))
    points=[(i,c) for i,c in points if i<stop]
    for op,tag in [('↔','Equivalent'),('→','If'),('∨','Either'),('∧','Both')]:
        pos=next((i for i,c in points if c==op),None)
        if pos is not None:
            return pre+tag+'\n'+child(s[:pos])+'\n'+child(s[pos+1:])
    return pre+'Assert «'+flat(s)+'»'

def reconstruct(s):
    lines=iter(s.splitlines())
    def parse(level):
        row=next(lines)
        if len(row)-len(row.lstrip()) != 2*level: raise ValueError(row)
        row=row.strip()
        def sub():return parse(level+1)
        op={'Both':'∧','Either':'∨','Equivalent':'↔','If':'→'}.get(row)
        if op: return f'({sub()} {op} {sub()})'
        tag,raw=re.fullmatch(r'(For every|Eventually|There exists|Let|Assert) «([^«»]+)»',row).groups()
        if tag=='Assert': return '('+raw+')'
        if tag=='Let': return '(let '+raw+'; '+sub()+')'
        return '('+{'For every':'∀','Eventually':'∀ᶠ','There exists':'∃'}[tag]+' '+raw+', '+sub()+')'
    result=parse(0)
    if next(lines,None) is not None: raise ValueError('Trailing content')
    return result

def extract(p,name):
    src=p.read_text()
    body=src.split('def '+name+' : Prop :=',1)[1].strip().split('\n\n')[0]
    return outline(body)
