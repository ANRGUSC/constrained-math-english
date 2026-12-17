"""Portable second implementation. It never replaces Lean verification."""
import re

OPS = dict(zip('and or iff implies not in × −'.split(),'∧ ∨ ↔ → ¬ ∈ * -'.split()))
OPS.update({k:k for k in '≤≥≠+-*/^=<>'})

def var(s):
    return re.fullmatch('[A-Za-z][0-9]*', s)

def expression(source,lex):
    toks=re.findall('[a-zA-Z0-9]+|[^ ]',source)
    pos=0
    def parse():
        nonlocal pos
        parts=[]
        while pos<len(toks) and toks[pos] not in (')',','):
            t=toks[pos]
            pos+=1
            if t in OPS:
                parts.append(OPS[t])
                continue
            if t.isdigit():
                parts.append(t)
                continue
            if t=='(':
                parts.append('('+parse()+')')
                assert toks[pos]==')'
                pos+=1
                continue
            f='v'+t if var(t) else lex[t]
            if pos<len(toks) and toks[pos]=='(':
                args=[]
                while True:
                    pos+=1
                    args.append(parse())
                    if toks[pos]==')':break
                    assert toks[pos]==','
                pos+=1
                if '$' in f:
                    for i,a in enumerate(args,1):
                        assert '$'+str(i) in f,(f,i)
                        f=f.replace('$'+str(i),a)
                else:
                    f+=''.join(' ('+a+')' for a in args)
                f='('+f+')'
            assert '$' not in f,f
            parts.append(f)
        assert parts
        return ' '.join(parts)
    result=parse()
    assert pos==len(toks)
    return result

def canonical_binder(raw, ex):
    """Equivalent binder spellings; keep expressions and binder order intact."""
    s=raw[2:] if ex and raw.startswith('a ') else raw
    simple=[('natural number ','natural'),('real number ','real'),
            ('rational number ','rational'),('complex number ','complex'),
            ('natural ','natural'),('real ','real'),('integer ','integer'),
            ('rational ','rational'),('complex ','complex'),('Boolean ','boolean'),
            ('finite index set ','finite type'),('finite small index set ','finite small type')]
    for prefix,sort in simple:
        if s.startswith(prefix):
            names=s[len(prefix):]
            if all(map(var,names.split(' '))):
                return names+' as '+sort
    if s.startswith('function '):
        parts=s[9:].split(' from ')
        if len(parts)==2 and var(parts[0]):
            domain_range=parts[1].split(' to ')
            if len(domain_range)==2 and all(domain_range):
                return parts[0]+' as functions('+','.join(domain_range)+')'
    for word,constructor in [('finite subset ','finiteSubsets'),('subset ','subsets')]:
        if s.startswith(word):
            parts=s[len(word):].split(' of ')
            if len(parts)==2 and var(parts[0]) and parts[1]:
                return parts[0]+' as '+constructor+'('+parts[1]+')'
    return raw

def translate(source,lex):
    rows=source.splitlines()
    index=0
    def expr(s):return expression(s,lex)
    def scope(level,active):
        nonlocal index
        row=rows[index]
        s=row.lstrip()
        assert len(row)-len(s)==level
        index+=1
        def more(names=()):
            assert not set(names)&active,(s,active)
            return '('+scope(level,active.union(names))+')'
        if s.startswith('Assume '):return '('+expr(s[7:])+') → '+more()
        if s.startswith('Let '):
            x,v=s[4:].split(' = ',1)
            assert var(x)
            return 'let v'+x+' := '+expr(v)+'; '+more([x])
        if s.startswith(('For every ','There exists ')):
            ex=s.startswith('There')
            q='∃ ' if ex else '∀ '
            raw=s[13 if ex else 10:]
            b=raw if '@'+raw in lex else canonical_binder(raw,ex)
            if '@'+b in lex:
                assert not ex
                raw=lex['@'+b]
                # Only binder heads are newly introduced. A type may depend on earlier names.
                declared=[name[1:] for group in re.findall(r"[({\[]([a-zA-Z0-9 ]+) :",raw)
                          for name in group.split() if name.startswith("v")]
                return q+raw+', '+more(declared)
            for word,op in [(' not in ',' ∉ '),(' distinct from ',' ≠ '),(' in ',' ∈ '),(' from ',' ≥ '),(' above ',' > '),
                            (' below ',' < '),(' through ',' ≤ ')]:
                if word in b and ' as ' not in b:
                    x,v=b.split(word)
                    assert var(x)
                    return q+'v'+x+op+expr(v)+', '+more([x])
            names,sort=b.split(' as ')
            names=names.split()
            assert len(set(names))==len(names) and all(map(var,names))
            if '@as '+sort in lex:
                assert not ex and '$1' in lex['@as '+sort]
                code=lex['@as '+sort]
                for i,name in enumerate(names,1):
                    mark='$'+str(i)
                    assert mark in code
                    code=code.replace(mark,'v'+name)
                assert '$' not in code
                return q+code+', '+more(names)
            return ''.join(q+'v'+x+' : '+expr(sort)+', ' for x in names)+more(names)
        if s=='Also' or re.fullmatch(r'Also: [A-Za-z0-9 -]+',s): a=scope(level+2,active)
        else:
            assert s.startswith(('Show ','Conclude '))
            a=expr(s[5 if s.startswith('Show ') else 9:])
        if index<len(rows) and len(rows[index])-len(rows[index].lstrip())==level:
            return '('+a+') ∧ '+more()
        return a
    result=scope(0,set())
    assert index==len(rows)
    return result

if __name__=='__main__':
    from check import docs,dictionary
    for name in ['tina','markov']:
        for key,body in docs(name).items():
            print(key, len(translate(body,dictionary(name))))
