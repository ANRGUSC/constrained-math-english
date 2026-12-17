"""Factor an outer chain of universal binders, hypotheses and lets into lines."""
import re
from witness import witness


def split(text):
    if not text.startswith('('):
        return text.split(' ',1)
    depth=0
    for i,c in enumerate(text):
        depth+=(c=='(')-(c==')')
        if depth==0:
            return text[:i+1],text[i+1:].lstrip()
    raise ValueError('Unclosed group')


def expand(lines):
    body=lines[-1].removeprefix('Then ')
    for line in reversed(lines[:-1]):
        if line.startswith('Assume '):
            body='('+line[7:]+') implies ('+body+')'
        elif line.startswith(('Let ', 'For every ')):
            body=line+' ('+body+')'
        else:
            raise ValueError(line)
    return body


def lines_for(text):
    lines=[]
    body=text
    while True:
        head=re.match(r'For every [a-z]+ [A-Za-z] ', body)
        local=re.match(r'Let [A-Za-z]+ be ',body)
        if head:
            line=head[0].rstrip()
            rest=body[head.end():]
        elif local:
            val,rest=split(body[local.end():])
            line=local[0]+val
        elif body.startswith('('):
            arg,rest=split(body)
            if not rest.startswith('implies '):
                break
            line='Assume '+arg[1:-1]
            rest=rest[8:]
        else:
            break
        if not rest.startswith('(') or split(rest)[1]:
            break
        lines.append(line)
        body=rest[1:-1]
    lines.append('Then '+body)
    if witness(expand(lines))!=witness(text):
        raise ValueError('Changed reading')
    return lines


def stats(text):
    d=m=0
    for c in text:
        d+=(c=='(')-(c==')')
        m=max(m,d)
    return len(re.findall('[A-Za-z0-9]+',text)),m
