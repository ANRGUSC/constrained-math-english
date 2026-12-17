"""Deterministic, non-authoritative reading view of controlled mathematical text.

This renderer never replaces the canonical reading or kernel correspondence.
Unknown domain vocabulary is displayed verbatim rather than guessed. Notices
overapproximate edge cases, since the renderer does not perform Lean elaboration.
"""
import argparse
import re
from pathlib import Path
from check import docs
from reference import canonical_binder

SYMBOLS = {'real':'ℝ','natural':'ℕ','integer':'ℤ','rational':'ℚ','complex':'ℂ',
           'boolean':'Bool','truth':'Prop','pi':'π','sequence':'(ℕ → ℝ)','unitInterval':'[0,1]','and':'∧','or':'∨','not':'¬',
           'implies':'⇒','iff':'⇔','in':'∈','×':'×','−':'−'}

def format_call(name, a):
    """Render only known structural forms, preserving explicit parentheses."""
    def par(s): return '('+s+')'
    n=len(a)
    if name=='functions' and n==2: return par(a[0]+' → '+a[1])
    if name=='pairs' and n==2: return par(a[0]+' × '+a[1])
    if name=='indices' and n==1: return '{0,…,'+a[0]+'−1}'
    if name in ('openInterval','closedInterval','leftClosed','rightClosed') and n==2:
        left,right={'openInterval':('(',')'),'closedInterval':('[',']'),
                    'leftClosed':('[',')'),'rightClosed':('(',']')}[name]
        return left+a[0]+', '+a[1]+right
    if name=='euclidean' and n==1: return 'ℝ^'+par(a[0])
    if name=='lists' and n==1: return 'finite words over '+par(a[0])
    if name=='subsets' and n==1: return 'subsets of '+par(a[0])
    if name=='finiteSubsets' and n==1: return 'finite subsets of '+par(a[0])
    if name=='map' and n==2: return par(a[0]+' ↦ '+a[1])
    if name in ('realMap','sequenceOf') and n==2:
        return par(a[0]+' ∈ '+('ℝ' if name=='realMap' else 'ℕ')+' ↦ '+a[1])
    if name in ('sum','product','every','someValue') and n==2:
        symbol={'sum':'Σ','product':'Π','every':'∀','someValue':'∃'}[name]
        return par(symbol+'['+a[0]+' : inferred] '+par(a[1]))
    if name in ('sumIn','sumOver','sumBefore','productIn','forMembers','allOf',
                'someOf','memberExists','throughIndex','belowIndex') and n==3:
        symbol={'sumIn':'Σ','sumOver':'Σ','sumBefore':'Σ','productIn':'Π',
                'forMembers':'∀','allOf':'∀','someOf':'∃','memberExists':'∃',
                'throughIndex':'∀','belowIndex':'∀'}[name]
        bounds = ('0 ≤ '+a[0]+' < '+a[1] if name=='sumBefore' else
                  a[0]+(' ≤ ' if name=='throughIndex' else ' < ') +a[1]
                  if name in ('throughIndex','belowIndex') else a[0]+' ∈ '+a[1])
        return par(symbol+'['+bounds+'] '+par(a[2]))
    if name=='when' and n==3: return par(a[1]+' if '+a[0]+'; otherwise '+a[2])
    if name=='abs' and n==1: return '|'+a[0]+'|'
    if name=='norm' and n==1: return '‖'+a[0]+'‖'
    if name=='reciprocal' and n==1: return par(par(a[0])+'⁻¹')
    if name=='matrixTranspose' and n==1: return par(a[0])+'ᵀ'
    if name=='matrixMultiply' and n==2: return par(a[0]+' · '+a[1])
    if name=='compose' and n==2: return par(a[0]+' ∘ '+a[1])
    if name in ('asReal','asComplex') and n==1:
        return par(a[0]+' : '+('ℝ' if name=='asReal' else 'ℂ'))
    if name=='asExtended' and n==1: return 'nonnegative part('+a[0]+') in ℝ≥0∞'
    if name=='select' and n==2: return 'elements of '+a[0]+' satisfying '+a[1]
    if name=='cardinality' and n==1: return '|'+a[0]+'|'
    if name in ('union','intersection','subset') and n==2:
        return par(a[0]+{'union':' ∪ ','intersection':' ∩ ','subset':' ⊆ '}[name]+a[1])
    return name+'('+', '.join(a)+')'

def expression(source):
    toks=re.findall(r'[A-Za-z0-9]+|[^ ]',source)
    pos=0
    def parse():
        nonlocal pos
        parts=[]
        while pos<len(toks) and toks[pos] not in (')',','):
            t=toks[pos];pos+=1
            if t=='(':
                parts.append('('+parse()+')')
                if toks[pos]!=')': raise ValueError('parenthesis')
                pos+=1
                continue
            if t in SYMBOLS or t in ('≤','≥','≠','+','-','*','/','^','=','<','>'):
                parts.append(SYMBOLS.get(t,t))
                continue
            if pos<len(toks) and toks[pos]=='(' and not t.isdigit():
                args=[]
                while True:
                    pos+=1;args.append(parse())
                    if toks[pos]==')':break
                    if toks[pos]!=',':raise ValueError('argument separator')
                pos+=1
                parts.append(format_call(t,args))
            else:parts.append(t)
        if not parts:raise ValueError('empty expression')
        return ' '.join(parts)
    try:
        result=parse()
        if pos!=len(toks):raise ValueError('unconsumed input')
        return result
    except (ValueError,IndexError,RecursionError):
        return source

def display_line(raw):
    s=raw.lstrip(); pad=raw[:len(raw)-len(s)]
    for prefix in ('Conclude ','Show ','Assume ','Let '):
        if s.startswith(prefix):
            return pad+('Conclude ' if prefix=='Show ' else prefix)+expression(s[len(prefix):])
    for prefix in ('For every ','There exists '):
        if s.startswith(prefix):
            b=canonical_binder(s[len(prefix):],prefix=='There exists ')
            if b.count(' as ')==1:
                x,t=b.split(' as ')
                # Do not erase class constraints, universe distinctions or binder order.
                return pad+prefix+x+' : '+expression(t)
            return raw
    return raw

NOTICES = [
    (r'/|\breciprocal\b', 'Division/inverse: for real and complex scalars a zero denominator gives zero. Natural-number division is floor division, also defined at zero. Matrix inverse has its separate nonsingular-inverse convention; inspect its hypotheses.'),
    (r'[-−]', 'Subtraction: on natural numbers it truncates at zero; on reals and integers it is ordinary signed subtraction. Check the operand types.'),
    (r'\bln\b', 'Real logarithm: log(0)=0; for negative x it is log(|x|). The usual positive-domain log is its restriction.'),
    (r'\bsqrt\b', 'Real square root: equals zero at nonpositive arguments.'),
    (r'\b(?:derivative|nthDerivative|iteratedDerivative)\b', 'Ordinary derivative is totalized to zero where it does not exist. Iterated derivative of order zero is the original function. Smoothness or HasDerivAt assumptions are essential when a conventional derivative is intended.'),
    (r'\b(?:sum|sumIn|sumBefore|sumOver|product|productIn|cardinality|finiteSubsets)\b', 'Finite sums over empty domains are zero, finite products are one. A finite subset can be empty.'),
    (r'\b(?:sum|product|every|someValue|map)\(', 'An index or variable without an explicit domain is inferred by type checking from its uses or enclosing definitions; the renderer does not guess it.'),
    (r'\b(?:asExtended|mixture|mixtureMeasure)\b', 'Conversion of a real to an extended nonnegative real clips negative values to zero. The weighted mixture is not a signed measure.'),
    (r'\b(?:variance|pairwiseIndependent|squareIntegrable)\b', 'Measure and variance: unless stated, the measure is not assumed normalized. Variance is the extended nonnegative integral of squared deviations from the integral mean, converted to real (infinity becomes zero). Pairwise independence means equality of measure of each intersection of measurable preimages with the product of their measures for distinct indices. SquareIntegrable means MemLp at exponent 2, including almost-everywhere strong measurability.'),
    (r'\b(?:orderedPartitions|partSize|partCount)\b', 'Ordered finpartitions: one copy of each partition of {0,…,n−1} into nonempty disjoint blocks, covering the set. Elements in a block are increasing; blocks are ordered by their greatest element, increasing. n=0 has the empty partition. n=2 has {0,1} and {0}|{1}; n=3 has five partitions. partSize is the size of the indicated block; partCount is the number of blocks.'),
    (r'\bposteriorScheme\b', 'Posterior scheme: signal weights form a finite distribution, each signal has a posterior distribution, and the weighted mixture of posteriors recovers the prior pointwise.'),
    (r'\bindices\b', 'The index domain indices(n) is empty for n=0; otherwise its elements are 0 through n−1.'),
    (r'\bdegree\b', 'Natural polynomial degree assigns zero to the zero polynomial; unlike the extended degree it has no minus-infinity value.'),
    (r'\brieszEnergy\b', 'The Riesz energy definition uses totalized distance powers and reciprocals. Coincident points are not automatically excluded; the pinned glossary gives the exact energy definition.'),
    (r'\b(?:supremum|infimum|sSup|sInf|supNormOn)\b', 'Supremum/infimum: inspect nonemptiness and boundedness, especially for conditionally complete orders and totalized extrema.'),
    (r'\b(?:finite small type|finite small index set|second type|second finite type|third finite type|second and third finite types)\b', 'Type sizes/universes: small means universe zero; numbered type levels are independently quantified. Keep these formal parameters in the approved canonical text.'),
    (r'decidable equality|decision procedure for adjacency|decidable finite type', 'Decidability parameters supply decision procedures, not a theorem conclusion. Preserve their order and scope even when mathematicians use classical logic implicitly.'),
]

def notices(source):
    return [message for pattern,message in NOTICES if re.search(pattern,source)]

def reading(name,source):
    view='\n'.join(display_line(line) for line in source.splitlines())
    result=[f'## {name}','', 'Mathematical reading aid (not a replacement for the controlled statement):','',
            '```text', view, '```','', 'Canonical CME:', '', '```text',source,'```','']
    flags=notices(source)
    if flags:
        result+=['**Check these conventions:**','']+['- '+n for n in flags]+['']
    return '\n'.join(result)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--profile',choices=['tina','markov','engineering','frontier','research50'],required=True)
    p.add_argument('--id',help='Optional reading identifier')
    p.add_argument('--output',type=Path)
    args=p.parse_args()
    group=docs(args.profile)
    if args.id:group={args.id:group[args.id]}
    result='# Mathematical reading aid\n\nThe canonical CME text is shown alongside a deterministic presentation of familiar mathematical notation and conservative convention notices. The presentation is informational, is not a second compiler, and is not a certificate of prose fidelity. Consult the pinned glossary for project-specific terms.\n\n'+'\n'.join(reading(k,v) for k,v in group.items())
    if args.output:args.output.write_text(result+'\n')
    else:print(result)

if __name__=='__main__':
    main()
