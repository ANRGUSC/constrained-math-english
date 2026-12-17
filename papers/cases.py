"""Source-derived clauses. Symbols in partial formulas are parameters, not paper model definitions."""
from pathlib import Path
import re

cases = {}
def bind(names, body):
    for name in reversed(names.split()):
        body = f'For every {name[2:] if ":" in name else "real"} {name[0]} ({body})'
    return body

def given(hyps, body):
    for hyp in reversed(hyps):
        body = f'({hyp}) implies ({body})'
    return body

def add(label, refs, names, text, lean, note):
    assert label not in cases
    cases[label] = (refs,names,text,lean,note)

add('lem:radner_projection','01','R d','R equals ((1 divided by 2) times (square of d))',
    '∀ R d : ℝ, R = 1 / 2 * d ^ 2',
    'd is the Q-norm of the projection residual. Missing closed policy subspace, projection existence, optimality and almost-sure uniqueness.')
add('cor:conditional_normal_equations','02 03','q u s b','((q times u) plus s) equals b',
    '∀ q u s b : ℝ, q*u+s=b',
    'Scalar component only. The matrix blocks, sum of conditional expectations, stationarity equivalence, sufficiency, heterogeneous information caveat and common-information reduction require the actual team model.')
add('thm:spatiotemporal_composition','07 07b','t T R I F e',
    'Let a be (exponential of ((negative of t) divided by T)) ((R equals (((1 minus (square of a)) times I) plus ((square of a) times F))) and ((0 is below I) implies ((1 minus (R divided by I)) equals ((exponential of (((negative of 2) times t) divided by T)) times (1 minus e)))))',
    '∀ t T R I F e : ℝ, let a := Real.exp (-t/T); R=(1-a^2)*I+a^2*F ∧ (0<I → 1-R/I=Real.exp (-2*t/T)*(1-e))',
    'R, I, F, e denote delayed, baseline and fresh regrets and omission share. Need synchronized observations, temporal model and quantification over finite-moment rules.')
add('thm:OU_stale_regret','08','t T R I',
    'R equals ((1 minus (exponential of (((negative of 2) times t) divided by T))) times I)',
    '∀ t T R I : ℝ, R=(1-Real.exp (-2*t/T))*I',
    'R is global regret, I baseline. Needs complete snapshot and stationary tracking hypotheses.')
add('thm:local_global_crossover','10','e t T L G',
    '((e is below 1) implies (Let b be ((1 divided by 2) times (log of (1 divided by (1 minus e)))) (((L is below G) iff (b is below (t divided by T))) and (((t divided by T) equals b) iff (L equals G))))) and ((e equals 1) implies (not (L is below G)))',
    '∀ e t T L G : ℝ, (e<1 → (let b := 1/2 * Real.log (1/(1-e)); (L<G ↔ b<t/T) ∧ (t/T=b ↔ L=G))) ∧ (e=1 → ¬L<G)',
    'The Lean equality clause is biconditional. Need temporal assumptions, positive baseline and the definitions of local and global regrets. Infinity is a manuscript convention.')
add('prop:aggregate_local','12','a u q g n e',
    '(u equals (a divided by (q plus g))) and (e equals (((square of g) times (n minus 1)) divided by ((q plus g) times (q plus (g times (n minus 1))))))',
    '∀ a u q g n e : ℝ, u=a/(q+g) ∧ e=g^2*(n-1)/((q+g)*(q+g*(n-1)))',
    'One component of the policy and the share. n represents the real cast of a count. Need independence, admissibility, uniqueness and optimality of the joint action.')
add('prop:canonical_eta_S','18','r l s e',
    'e equals ((l divided by (l plus (2 times s))) times (exponential of (((negative of 2) times r) divided by l)))',
    '∀ r l s e : ℝ, e=l/(l+2*s)*Real.exp (-2*r/l)',
    'l and s are relevance and correlation lengths. Need the Gaussian field, loss, time, position, radius domain and observation map.')
add('thm:canonical_optimal_radius','19 19b','l s v T x',
    '(x equals ((l divided by 2) times (greaterOf (log of ((l plus (v times T)) divided by (l plus (2 times s)))) and 0))) and ((0 is below x) iff ((2 times s) is below (v times T)))',
    '∀ l s v T x : ℝ, x=l/2*max (Real.log ((l+v*T)/(l+2*s))) 0 ∧ (0<x ↔ 2*s<v*T)',
    'Radius and positivity only. Need global uniqueness for field regret and four comparative statics. C19.AlgebraicStatement is superseded.')

add('prop:phase','','A B C d',
    'Let u be ((C minus (root of ((square of C) minus (A times B)))) divided by (greaterOf A and B)) (d equals (u divided by (1 plus u)))',
    '∀ A B C d : ℝ, let u := (C-Real.sqrt (C^2-A*B))/max A B; d=u/(1+u)',
    'Negative persistence threshold only. Need positive and independent branches, admissible source masses, word support and tie cases.')
add('thm:two','','D C S B h:function R',
    'R equals (S times ((h at (B divided by S)) minus (h at ((D minus C) divided by S))))',
    '∀ (D C S B : ℝ) (h : MapR) (R : ℝ), R=S*(h (B/S)-h ((D-C)/S))',
    'Second rate branch in bits. h stands for binary entropy. Need support, variance, zero rate and channel optimality. Paper starts this branch strictly above the threshold, Lean also evaluates it at equality.')
add('thm:three','','D u s S',
    '(3 times D) equals ((s plus (u divided by (1 plus u))) plus (S times ((u times (1 plus (2 times u))) divided by ((1 plus u) plus (square of u)))))',
    '∀ D u s S : ℝ, 3*D=s+u/(1+u)+S*(u*(1+2*u)/(1+u+u^2))',
    'Middle distortion equation with s=s₂ and S=S₀₁. Need unique root interval, word classes, support changes, normalizers and rate/variance across all branches.')
add('thm:four','','w s e L k',
    'w equals (greaterOf ((s divided by e) minus (L divided by k)) and 0)',
    '∀ w s e L k : ℝ, w=max (s/e-L/k) 0',
    'One class mass. Missing sorted group optimization, empty groups, parity endpoint rules, derivative, distortion, rate, variance and entry or exit thresholds.')
add('prop:rec','','h z p H',
    '(h is below z) implies (H equals (p times ((1 minus (z times h)) divided by (z minus h))))',
    '∀ h z p H : ℝ, h<z → H=p*((1-z*h)/(z-h))',
    'Single enabled step with p denoting persistence. The Lean claim requires every earlier step enabled. Need maximum over positive prefixes, feasibility and decreasing thresholds. Never iterate by restarting after failure.')
add('thm:varentropy','','s g p v',
    'v equals (s plus ((2 times g) divided by (1 minus p)))',
    '∀ s g p v : ℝ, v=s+2*g/(1-p)',
    'Limiting variance formula with s=edge variance and p=persistence. Need path laws, lagged sums, full support, asymptotics and remainder.')
add('conj:hier','','R V n Q x',
    'x equals (R plus ((root of (V divided by n)) times Q))',
    '∀ R V n Q x : ℝ, x=R+Real.sqrt (V/n)*Q',
    'Leading approximation only. No locked target. Need operational coding rate, differentiability, Gaussian quantile and little-o remainder. This conjecture stays open.')
add('lem:cut','','P:law J:function L:function R:function p',
    '(expectation of (Map x to (square of (((J at x) minus (L at x)) minus (R at x)))) under P) is at most p',
    '∀ (P : Law) (J L R : MapR) (p : ℝ), expectation P (fun x => (J x-L x-R x)^2) ≤ p',
    'Expected squared residual under a finite law on encoded outcomes. Need the true adjacent-word law, optimal scores, independence and the common multiplier.')
add('thm:common','','x y p k',
    '(magnitude of (x minus y)) is at most ((1 plus (root of 2)) times (root of (p divided by k)))',
    '∀ x y p k : ℝ, |x-y| ≤ (1+Real.sqrt 2)*Real.sqrt (p/k)',
    'Finite-size bound, p denotes persistence and k a positive block length. Missing optimal marginals, continuous limiting curve, differentiability, positivity and convergence.')
add('cor:positive','','p t W',
    '((((1 minus (2 times p)) times (root of (p times (1 minus p)))) divided by 2) times (fourthPower of ((2 times (log of (cosh of (t divided by 2)))) divided by t))) is at most W',
    '∀ p t W : ℝ, ((1-2*p)*Real.sqrt (p*(1-p))/2)*(2*Real.log (Real.cosh (t/2))/t)^4 ≤ W',
    'Lower bound with persistence expanded. Need 0<p<1/2, positive multiplier, actual deviation limit for all optimal families and its existence.')
add('prop:converse','','p Q x',
    '((root of ((p times (1 minus p)) times (square of ((log of ((1 minus p) divided by p)) divided by (log of 2))))) times Q) is at most x',
    '∀ p Q x : ℝ, Real.sqrt (p*(1-p)*(Real.log ((1-p)/p)/Real.log 2)^2)*Q ≤ x',
    'x represents a finite liminf only. The actual eventual-bound formulation also allows infinity. Missing coding distributions, quantile definition, parameter range and asymptotic quantifiers.')

def balance():
    smooth = [
        '0 is below T','0 is below D','t is C1 on S','e is C1 on S',
        'For every real r ((r is in S) implies (0 is at most (derivative of t within S at r)))',
        'For every real r ((r is in S) implies ((derivative of e within S at r) is at most 0))',
        'For every real r ((r is in S) implies ((0 is at most (e at r)) and ((e at r) is below 1)))']
    goal = given(['x is in (open interval 0 to D)','x maximizes G on S'],
        '(derivative of (Map r to (log of (1 minus (e at r)))) at x) equals ((2 times (derivative of t at x)) divided by T)')
    gain = 'Map r to ((1 minus (e at r)) times (exponential of (((negative of 2) times (t at r)) divided by T)))'
    body = given(smooth, f'Let G be ({gain}) ({bind("x",goal)})')
    return bind('e:function t:function T D',f'Let S be (closed interval 0 to D) ({body})')
