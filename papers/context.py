"""Explicit mathematical contexts. No reference to the expected statement in the translation."""
from witness import witness
from cases import cases, given, bind
import json

preamble="""
open RosettaMath.Research
set_option maxRecDepth 32000
set_option maxHeartbeats 8000000
noncomputable section
"""
records={}
def context(key,statement,scope,symbols,text):
    records[key]=(statement,scope,symbols,text)

def bridge(key):
    expected,scope,symbols,text=records[key]
    ast,canonical=witness(text)
    args=[]
    for name,value in symbols.items():
        sort='real'
        if isinstance(value,tuple):
            sort,value=value
        args.append(f'("{name}", .{sort} (fun _ => {value}))')
    return f"""
namespace Reading{key}
def phrase : RosettaMath.Phrase := {ast}
theorem spelling : phrase.clean ∧ RosettaMath.render phrase = {json.dumps(canonical)} :=
  ⟨(RosettaMath.clean_iff _).mp (by rfl), by rfl⟩

def assembled : Prop :=
  {scope}
    (openMeaning [{', '.join(args)}] phrase).get (by rfl)

theorem locked : assembled = {expected} := by rfl
#print axioms locked
#print axioms spelling
end Reading{key}
"""

model="""∀ {ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω]
    (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ]
    (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ)"""
temporal='TemporalAssumption μ θ T t τ →'
base=model+', '+temporal
rad=model+' (r : ℕ∞), '+temporal
inf='M.Rinf μ (θ t)'
globalR='M.Rglob μ (θ (t - τ)) (θ t)'
delay='M.R μ r (θ (t - τ)) (θ t)'
positive=' 0 < '+inf+' →'
context('C07','C07.Statement',rad,dict(t='τ',T='T',R=delay,I=inf,F='M.R μ r (θ t) (θ t)'),
        'Let a be (exponential of ((negative of t) divided by T)) (R equals (((1 minus (square of a)) times I) plus ((square of a) times F)))')
context('C07b','C07b.Statement',rad+positive,dict(t='τ',T='T',R=delay,I=inf,e='M.etaS μ r (θ t)'),
        '(1 minus (R divided by I)) equals ((exponential of (((negative of 2) times t) divided by T)) times (1 minus e))')
context('C08','C08.Statement',base,dict(t='τ',T='T',R=globalR,I=inf),cases['thm:OU_stale_regret'][2])
context('C10','C10.Statement',base+positive,dict(e='M.etaS μ 0 (θ t)',t='τ',T='T',L='M.Rloc μ (θ t)',G=globalR),
        cases['thm:local_global_crossover'][2])
field="""∀ {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (θ : ℝ → ℝ → Ω → ℝ)"""
hyp='CanonicalField μ θ σ ℓs T → σ ≠ 0 → 0 < ℓc → 0 < q →'
context('C18','C18.Statement',field+' (σ ℓs T ℓc q : ℝ), '+hyp+' ∀ z t r : ℝ, 0 ≤ r →',
        dict(r='r',l='ℓc',s='ℓs',e='lineEtaS μ q θ ℓc r z t'),cases['prop:canonical_eta_S'][2])

def radius(l='l',s='s',v='v',t='T'):
    return f'(({l} divided by 2) times (greaterOf (log of (({l} plus ({v} times {t})) divided by ({l} plus (2 times {s})))) and 0))'

context('C19','C19.Statement',field+' (σ ℓs T ℓc q v : ℝ), '+hyp+' 0 < v → ∀ z t : ℝ,',
        dict(l='ℓc',s='ℓs',v='v',T='T',R=('fn','fun r => lineR μ q θ ℓc r (r / v) z t')),
        f'Let x be {radius()} ((For every real r ((0 is at most r) implies ((r differs from x) implies ((R at x) is below (R at r))))) and ((0 is below x) iff ((2 times s) is below (v times T))))')
def comparisons():
    goals=[]
    for arg in ['T','v','s','l']:
        y=radius(**{arg.lower():'y'})
        hyps=[f'{arg} is below y']
        if arg=='s':
            hyps.append('(2 times y) is below (v times T)')
        goals.append(bind('y',given(hyps,f'{y} is below x' if arg=='s' else f'x is below {y}')))
    a,b,c,d=goals
    return bind('l s v T',given(['0 is below '+x for x in 'lsvT']+['(2 times s) is below (v times T)'],
        f'Let x be {radius()} (({a}) and (({b}) and (({c}) and ({d}))))'))
context('C19b','C19b.Statement','',{},comparisons())

from pathlib import Path
from cases import balance
folder=Path(__file__).parent
def radiusText():
    return json.loads((folder/'radius.inc').read_text().split('radiusText := ')[1].splitlines()[0])
context('C16','C16.Statement','',{},radiusText())
context('C15','Marginal.expanded','',{},balance())

def tina_checks():
    balance_proof=(folder/'balance.inc').read_text().split('def expanded')[1]
    return preamble+"""
namespace TinaV2
open MeasureTheory ProbabilityTheory Matrix Real Set Filter Topology Asymptotics
namespace Marginal
def expanded"""+balance_proof.replace('expanded ↔ Statement','expanded ↔ C15.Statement')+"""
#print axioms Marginal.bridge
"""+''.join(bridge(k) for k in records if k.startswith("C"))+'\nend TinaV2\n'

context('Positive','VarianceLimit.QuantitativePositivityStatement',
    '∀ p τ : ℝ, 0 < p → p < 1/2 → 0 < τ →',
    dict(p='p',t='τ',Limits=('region','''fun W => ∀ q : (n : ℕ) → Word n → ℝ,
        (∀ n, Optimal (mass p n) τ (distance n) (q n)) →
        Tendsto (fun n => VarianceLimit.omegaAt p τ n (q n)) atTop (𝓝 W)''')),
    'There exists real W ((0 is below W) and (('+cases['cor:positive'][2]+') and (W is in Limits)))')
context('Lower','Converse.LowDistortionConverseStatement',
    '∀ p D ε : ℝ, 0<p → p<1/2 → 0<D → D≤Recurrence.grayD p → 0<ε → ε<1 →',
    dict(p='p',Q='Converse.upperQuantile ε',Gap=('seq','''fun n : ℕ => Real.sqrt ((n:ℝ)+1)*
        (Converse.operationalRate p D ε n-VarianceLimit.rateBits p D)''')),
    'Gap has liminf at least '+cases['prop:converse'][2].split(' is at most')[0])

def markov_checks():
    return preamble+"""
namespace BlockHierarchy
open Cut Filter Topology
"""+bridge('Positive')+bridge('Lower')+'\nend BlockHierarchy\n'
