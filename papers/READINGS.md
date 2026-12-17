# Development readings

Each context is part of the specification. Formula exercises have free parameters. Reverse outlines derive from Lean and supply no independent evidence about the paper. See README for the grammar.

## [thm:spatiotemporal_composition](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L379)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### C07

    Let a be (exponential of ((negative of t) divided by T)) (R equals (((1 minus (square of
              a)) times I) plus ((square of a) times F)))

Lean context and dictionary

    ∀ {ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω]
        (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ]
        (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ) (r : ℕ∞), TemporalAssumption μ θ T t τ →
    t := τ
    T := T
    R := M.R μ r (θ (t - τ)) (θ t)
    I := M.Rinf μ (θ t)
    F := M.R μ r (θ t) (θ t)

### C07b

    (1 minus (R divided by I)) equals ((exponential of (((negative of 2) times t) divided by
          T)) times (1 minus e))

Lean context and dictionary

    ∀ {ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω]
        (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ]
        (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ) (r : ℕ∞), TemporalAssumption μ θ T t τ → 0 < M.Rinf μ (θ t) →
    t := τ
    T := T
    R := M.R μ r (θ (t - τ)) (θ t)
    I := M.Rinf μ (θ t)
    e := M.etaS μ r (θ t)

Separate formula exercise with parameters t T R I F e

    Let a be (exponential of ((negative of t) divided by T)) ((R equals (((1 minus (square
                of a)) times I) plus ((square of a) times F))) and ((0 is below I) implies
        ((1 minus (R divided by I)) equals ((exponential of (((negative of 2) times t)
                divided by T)) times (1 minus e)))))

R, I, F, e denote delayed, baseline and fresh regrets and omission share. Need synchronized observations, temporal model and quantification over finite-moment rules.

<details><summary>Reverse outline of TinaV2.C07.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C07.lean)

    For every «{ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω] (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ] (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ) (r : ℕ∞)»
      If
        Assert «TemporalAssumption μ θ T t τ»
        Assert «M.R μ r (θ (t - τ)) (θ t) = (1 - exp (-τ / T) ^ 2) * M.Rinf μ (θ t) + exp (-τ / T) ^ 2 * M.R μ r (θ t) (θ t)»

</details>

<details><summary>Reverse outline of TinaV2.C07b.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C07b.lean)

    For every «{ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω] (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ] (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ) (r : ℕ∞)»
      If
        Assert «TemporalAssumption μ θ T t τ»
        If
          Assert «0 < M.Rinf μ (θ t)»
          Assert «1 - M.R μ r (θ (t - τ)) (θ t) / M.Rinf μ (θ t) = exp (-2 * τ / T) * (1 - M.etaS μ r (θ t))»

</details>

## [thm:OU_stale_regret](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L453)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### C08

R equals ((1 minus (exponential of (((negative of 2) times t) divided by T))) times I)

Lean context and dictionary

    ∀ {ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω]
        (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ]
        (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ), TemporalAssumption μ θ T t τ →
    t := τ
    T := T
    R := M.Rglob μ (θ (t - τ)) (θ t)
    I := M.Rinf μ (θ t)

Separate formula exercise with parameters t T R I

R equals ((1 minus (exponential of (((negative of 2) times t) divided by T))) times I)

R is global regret, I baseline. Needs complete snapshot and stationary tracking hypotheses.

<details><summary>Reverse outline of TinaV2.C08.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C08.lean)

    For every «{ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω] (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ] (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ)»
      If
        Assert «TemporalAssumption μ θ T t τ»
        Assert «M.Rglob μ (θ (t - τ)) (θ t) = (1 - exp (-2 * τ / T)) * M.Rinf μ (θ t)»

</details>

## [thm:local_global_crossover](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L497)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### C10

    ((e is below 1) implies (Let b be ((1 divided by 2) times (log of (1 divided by (1 minus
                e)))) (((L is below G) iff (b is below (t divided by T))) and (((t divided
                by T) equals b) iff (L equals G))))) and ((e equals 1) implies (not (L is
          below G)))

Lean context and dictionary

    ∀ {ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω]
        (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ]
        (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ), TemporalAssumption μ θ T t τ → 0 < M.Rinf μ (θ t) →
    e := M.etaS μ 0 (θ t)
    t := τ
    T := T
    L := M.Rloc μ (θ t)
    G := M.Rglob μ (θ (t - τ)) (θ t)

Separate formula exercise with parameters e t T L G

    ((e is below 1) implies (Let b be ((1 divided by 2) times (log of (1 divided by (1 minus
                e)))) (((L is below G) iff (b is below (t divided by T))) and (((t divided
                by T) equals b) iff (L equals G))))) and ((e equals 1) implies (not (L is
          below G)))

The Lean equality clause is biconditional. Need temporal assumptions, positive baseline and the definitions of local and global regrets. Infinity is a manuscript convention.

<details><summary>Reverse outline of TinaV2.C10.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C10.lean)

    For every «{ι κ α Ω : Type} [Fintype ι] [Fintype κ] [Fintype α] [MeasurableSpace Ω] (M : Model ι κ α) (μ : Measure Ω) [IsProbabilityMeasure μ] (θ : ℝ → Ω → κ → ℝ) (T t τ : ℝ)»
      If
        Assert «TemporalAssumption μ θ T t τ»
        If
          Assert «0 < M.Rinf μ (θ t)»
          Let «η0 := M.etaS μ 0 (θ t)»
            Both
              If
                Assert «η0 < 1»
                Both
                  Equivalent
                    Assert «M.Rloc μ (θ t) < M.Rglob μ (θ (t - τ)) (θ t)»
                    Assert «rhoStar η0 < τ / T»
                  Equivalent
                    Assert «τ / T = rhoStar η0»
                    Assert «M.Rloc μ (θ t) = M.Rglob μ (θ (t - τ)) (θ t)»
              If
                Assert «η0 = 1»
                Assert «¬ M.Rloc μ (θ t) < M.Rglob μ (θ (t - τ)) (θ t)»

</details>

## [prop:aggregate_local](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L577)

**Partial only.**

Separate formula exercise with parameters a u q g n e

    (u equals (a divided by (q plus g))) and (e equals (((square of g) times (n minus 1))
        divided by ((q plus g) times (q plus (g times (n minus 1))))))

One component of the policy and the share. n represents the real cast of a count. Need independence, admissibility, uniqueness and optimality of the joint action.

<details><summary>Reverse outline of TinaV2.C12.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C12.lean)

    For every «(n : ℕ) (q γ σ : ℝ)»
      If
        Assert «2 ≤ n»
        If
          Assert «0 < q»
          If
            Assert «0 ≤ γ»
            If
              Assert «0 < σ»
              For every «(M : Model (Fin n) (Fin n) (Fin n))»
                If
                  Assert «IsAggregateModel M q γ»
                  For every «{Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (now : Ω → Fin n → ℝ)»
                    If
                      Assert «AggregateState μ now σ»
                      Both
                        Both
                          There exists «g : Rule M.actor (fun i => M.Scope 0 i → ℝ)»
                            Both
                              Assert «Admissible μ (M.obs 0 now) g»
                              Both
                                For every «ω i»
                                  Assert «jointAction g (M.obs 0 now) ω i = now ω i / (q + γ)»
                                Assert «excessCost μ M.Q (M.target now) (jointAction g (M.obs 0 now)) = M.Rloc μ now»
                          For every «g : Rule M.actor (fun i => M.Scope 0 i → ℝ)»
                            If
                              Assert «Admissible μ (M.obs 0 now) g»
                              If
                                Assert «excessCost μ M.Q (M.target now) (jointAction g (M.obs 0 now)) ≤ M.Rloc μ now»
                                Assert «jointAction g (M.obs 0 now) =ᵐ[μ] fun ω i => now ω i / (q + γ)»
                        Both
                          Assert «M.Rinf μ now = aggRinf n q γ σ»
                          Both
                            Assert «M.Rloc μ now = aggRloc n q γ σ»
                            Assert «M.etaS μ 0 now = aggEta n q γ»

</details>

## [thm:marginal_balance](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L733)

**Closed CME under the gain formulation.** The proof expands smoothness and obtains feasibility from interiority.

[The section assumes a positive baseline](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L698-L708). See [the weak and strict comparison proofs](Gain.lean).

### C15

Reading aid, with each assumption applying to the remaining lines

    For every function e
    For every function t
    For every real T
    For every real D
    Let S be (closed interval 0 to D)
    Assume 0 is below T
    Assume 0 is below D
    Assume t is C1 on S
    Assume e is C1 on S
    Assume For every real r ((r is in S) implies (0 is at most (derivative of t within S at r)))
    Assume For every real r ((r is in S) implies ((derivative of e within S at r) is at most 0))
    Assume For every real r ((r is in S) implies ((0 is at most (e at r)) and ((e at r) is below 1)))
    Let G be (Map r to ((1 minus (e at r)) times (exponential of (((negative of 2) times (t at r)) divided by T))))
    For every real x
    Assume x is in (open interval 0 to D)
    Assume x maximizes G on S
    Then (derivative of (Map r to (log of (1 minus (e at r)))) at x) equals ((2 times (derivative of t at x)) divided by T)

Grouping depth changes from 21 to 6.

<details><summary>Controlled text</summary>

    For every function e (For every function t
      (For every real T (For every real D (Let S be (closed interval 0 to D) ((0 is below T)
              implies ((0 is below D) implies ((t is C1 on S) implies ((e is C1 on S)
                    implies ((For every real r ((r is in S) implies (0 is at most
                      (derivative of t within S at r)))) implies ((For every real r ((r is
                      in S) implies ((derivative of e within S at r) is at most 0))) implies
                      ((For every real r ((r is in S) implies ((0 is at most (e at r)) and
                      ((e at r) is below 1)))) implies
                      (Let G be (Map r to ((1 minus (e at r)) times (exponential of
                      (((negative of 2) times (t at r)) divided by T))))
                      (For every real x ((x is in (open interval 0 to D)) implies ((x
                      maximizes G on S) implies ((derivative of (Map r to (log of (1 minus
                      (e at r)))) at x) equals ((2 times (derivative of t at x)) divided by
                      T)))))))))))))))))

</details>

<details><summary>Reverse outline of TinaV2.C15.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C15.lean)

    For every «(η τ : ℝ → ℝ) (T D : ℝ)»
      If
        Assert «0 < T»
        If
          Assert «SmoothCurves η τ D»
          For every «rstar ∈ Ioo 0 D»
            If
              Assert «IsMaxOn (gain η τ T) (Icc 0 D) rstar»
              Assert «deriv (fun r => log (1 - η r)) rstar = 2 * deriv τ rstar / T»

</details>

## [prop:generic_exponential_radius](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L773)

**Closed CME under the gain formulation.** Strict superiority is required over all distinct feasible competitors, also with a nonnegative cap.

[The section assumes a positive baseline](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L698-L708). See [the weak and strict comparison proofs](Gain.lean).

### C16

Reading aid, with each assumption applying to the remaining lines

    For every real a
    For every real l
    For every real v
    For every real T
    Assume 0 is below a
    Assume a is below 1
    Assume 0 is below l
    Assume 0 is below v
    Assume 0 is below T
    Let G be (Map r to ((1 minus (a times (exponential of (((negative of 2) times r) divided by l)))) times (exponential of (((negative of 2) times (r divided by v)) divided by T))))
    Let b be (a times (1 plus ((v times T) divided by l)))
    Let x be ((l divided by 2) times (greaterOf (log of b) and 0))
    Then (For every real r ((0 is at most r) implies ((r differs from x) implies ((G at r) is below (G at x))))) and (((0 is below x) iff (1 is below b)) and (For every real D ((0 is at most D) implies (Let c be (lesserOf D and x) (For every real r ((r is in (closed interval 0 to D)) implies ((r differs from c) implies ((G at r) is below (G at c)))))))))

Grouping depth changes from 21 to 9.

<details><summary>Controlled text</summary>

    For every real a (For every real l (For every real v
        (For every real T ((0 is below a) implies ((a is below 1) implies ((0 is below l)
                implies ((0 is below v) implies ((0 is below T) implies
                    (Let G be (Map r to ((1 minus (a times (exponential of (((negative of 2)
                      times r) divided by l)))) times (exponential of (((negative of 2)
                      times (r divided by v)) divided by T))))
                      (Let b be (a times (1 plus ((v times T) divided by l)))
                      (Let x be ((l divided by 2) times (greaterOf (log of b) and 0)) ((For
                      every real r ((0 is at most r) implies ((r differs from x) implies ((G
                      at r) is below (G at x))))) and (((0 is below x) iff (1 is below b))
                      and (For every real D ((0 is at most D) implies
                      (Let c be (lesserOf D and x)
                      (For every real r ((r is in (closed interval 0 to D)) implies ((r
                      differs from c) implies ((G at r) is below (G at
                      c)))))))))))))))))))))

</details>

<details><summary>Reverse outline of TinaV2.C16.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C16.lean)

    For every «(η0 ℓc v T : ℝ)»
      If
        Assert «0 < η0»
        If
          Assert «η0 < 1»
          If
            Assert «0 < ℓc»
            If
              Assert «0 < v»
              If
                Assert «0 < T»
                Let «G : ℝ → ℝ := gain (fun r => η0 * exp (-2 * r / ℓc)) (fun r => r / v) T»
                  Let «rstar := expRadius η0 ℓc v T»
                    Both
                      For every «r»
                        If
                          Assert «0 ≤ r»
                          If
                            Assert «r ≠ rstar»
                            Assert «G r < G rstar»
                      Both
                        Equivalent
                          Assert «0 < rstar»
                          Assert «1 < η0 * (1 + v * T / ℓc)»
                        For every «D»
                          If
                            Assert «0 ≤ D»
                            For every «r ∈ Icc 0 D»
                              If
                                Assert «r ≠ min D rstar»
                                Assert «G r < G (min D rstar)»

</details>

## [prop:canonical_eta_S](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L872)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### C18

    e equals ((l divided by (l plus (2 times s))) times (exponential of (((negative of 2)
            times r) divided by l)))

Lean context and dictionary

    ∀ {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
        (θ : ℝ → ℝ → Ω → ℝ) (σ ℓs T ℓc q : ℝ), CanonicalField μ θ σ ℓs T → σ ≠ 0 → 0 < ℓc → 0 < q → ∀ z t r : ℝ, 0 ≤ r →
    r := r
    l := ℓc
    s := ℓs
    e := lineEtaS μ q θ ℓc r z t

Separate formula exercise with parameters r l s e

    e equals ((l divided by (l plus (2 times s))) times (exponential of (((negative of 2)
            times r) divided by l)))

l and s are relevance and correlation lengths. Need the Gaussian field, loss, time, position, radius domain and observation map.

<details><summary>Reverse outline of TinaV2.C18.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C18.lean)

    For every «{Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (θ : ℝ → ℝ → Ω → ℝ) (σ ℓs T ℓc q : ℝ)»
      If
        Assert «CanonicalField μ θ σ ℓs T»
        If
          Assert «σ ≠ 0»
          If
            Assert «0 < ℓc»
            If
              Assert «0 < q»
              For every «(z t r : ℝ)»
                If
                  Assert «0 ≤ r»
                  Assert «lineEtaS μ q θ ℓc r z t = ℓc / (ℓc + 2 * ℓs) * exp (-2 * r / ℓc)»

</details>

## [thm:canonical_optimal_radius](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L899)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### C19

    Let x be ((l divided by 2) times (greaterOf (log of ((l plus (v times T)) divided by (l
              plus (2 times s)))) and 0)) ((For every real r ((0 is at most r) implies ((r
              differs from x) implies ((R at x) is below (R at r))))) and ((0 is below x)
        iff ((2 times s) is below (v times T))))

Lean context and dictionary

    ∀ {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
        (θ : ℝ → ℝ → Ω → ℝ) (σ ℓs T ℓc q v : ℝ), CanonicalField μ θ σ ℓs T → σ ≠ 0 → 0 < ℓc → 0 < q → 0 < v → ∀ z t : ℝ,
    l := ℓc
    s := ℓs
    v := v
    T := T
    R := fun r => lineR μ q θ ℓc r (r / v) z t

### C19b

Reading aid, with each assumption applying to the remaining lines

    For every real l
    For every real s
    For every real v
    For every real T
    Assume 0 is below l
    Assume 0 is below s
    Assume 0 is below v
    Assume 0 is below T
    Assume (2 times s) is below (v times T)
    Let x be ((l divided by 2) times (greaterOf (log of ((l plus (v times T)) divided by (l plus (2 times s)))) and 0))
    Then (For every real y ((T is below y) implies (x is below ((l divided by 2) times (greaterOf (log of ((l plus (v times y)) divided by (l plus (2 times s)))) and 0))))) and ((For every real y ((v is below y) implies (x is below ((l divided by 2) times (greaterOf (log of ((l plus (y times T)) divided by (l plus (2 times s)))) and 0))))) and ((For every real y ((s is below y) implies (((2 times y) is below (v times T)) implies (((l divided by 2) times (greaterOf (log of ((l plus (v times T)) divided by (l plus (2 times y)))) and 0)) is below x)))) and (For every real y ((l is below y) implies (x is below ((y divided by 2) times (greaterOf (log of ((y plus (v times T)) divided by (y plus (2 times s)))) and 0)))))))

Grouping depth changes from 22 to 12.

<details><summary>Controlled text</summary>

    For every real l (For every real s (For every real v
        (For every real T ((0 is below l) implies ((0 is below s) implies ((0 is below v)
                implies ((0 is below T) implies (((2 times s) is below (v times T)) implies
                    (Let x be ((l divided by 2) times (greaterOf (log of ((l plus (v times
                      T)) divided by (l plus (2 times s)))) and 0)) ((For every real y ((T
                      is below y) implies (x is below ((l divided by 2) times (greaterOf
                      (log of ((l plus (v times y)) divided by (l plus (2 times s)))) and
                      0))))) and ((For every real y ((v is below y) implies (x is below ((l
                      divided by 2) times (greaterOf (log of ((l plus (y times T)) divided
                      by (l plus (2 times s)))) and 0))))) and ((For every real y ((s is
                      below y) implies (((2 times y) is below (v times T)) implies (((l
                      divided by 2) times (greaterOf (log of ((l plus (v times T)) divided
                      by (l plus (2 times y)))) and 0)) is below x)))) and
                      (For every real y ((l is below y) implies (x is below ((y divided by
                      2) times (greaterOf (log of ((y plus (v times T)) divided by (y plus
                      (2 times s)))) and 0)))))))))))))))))

</details>

Separate formula exercise with parameters l s v T x

    (x equals ((l divided by 2) times (greaterOf (log of ((l plus (v times T)) divided by (l
                plus (2 times s)))) and 0))) and ((0 is below x) iff ((2 times s) is below
        (v times T)))

Radius and positivity only. Need global uniqueness for field regret and four comparative statics. C19.AlgebraicStatement is superseded.

<details><summary>Reverse outline of TinaV2.C19.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C19.lean)

    For every «{Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (θ : ℝ → ℝ → Ω → ℝ) (σ ℓs T ℓc q v : ℝ)»
      If
        Assert «CanonicalField μ θ σ ℓs T»
        If
          Assert «σ ≠ 0»
          If
            Assert «0 < ℓc»
            If
              Assert «0 < q»
              If
                Assert «0 < v»
                For every «(z t : ℝ)»
                  Let «R : ℝ → ℝ := fun r => lineR μ q θ ℓc r (r / v) z t»
                    Let «rstar := canonRadius ℓc ℓs v T»
                      Both
                        For every «r»
                          If
                            Assert «0 ≤ r»
                            If
                              Assert «r ≠ rstar»
                              Assert «R rstar < R r»
                        Equivalent
                          Assert «0 < rstar»
                          Assert «2 * ℓs < v * T»

</details>

<details><summary>Reverse outline of TinaV2.C19b.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C19b.lean)

    For every «(ℓc ℓs v T : ℝ)»
      If
        Assert «0 < ℓc»
        If
          Assert «0 < ℓs»
          If
            Assert «0 < v»
            If
              Assert «0 < T»
              If
                Assert «2 * ℓs < v * T»
                Both
                  For every «T'»
                    If
                      Assert «T < T'»
                      Assert «canonRadius ℓc ℓs v T < canonRadius ℓc ℓs v T'»
                  Both
                    For every «v'»
                      If
                        Assert «v < v'»
                        Assert «canonRadius ℓc ℓs v T < canonRadius ℓc ℓs v' T»
                    Both
                      For every «ℓs'»
                        If
                          Assert «ℓs < ℓs'»
                          If
                            Assert «2 * ℓs' < v * T»
                            Assert «canonRadius ℓc ℓs' v T < canonRadius ℓc ℓs v T»
                      For every «ℓc'»
                        If
                          Assert «ℓc < ℓc'»
                          Assert «canonRadius ℓc ℓs v T < canonRadius ℓc' ℓs v T»

</details>

## [lem:radner_projection](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/technical-appendices-v3.tex#L147)

**Partial only.**

Separate formula exercise with parameters R d

R equals ((1 divided by 2) times (square of d))

d is the Q-norm of the projection residual. Missing closed policy subspace, projection existence, optimality and almost-sure uniqueness.

<details><summary>Reverse outline of TinaV2.C01.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C01.lean)

    Both
      For every «{ι α Ω : Type} [Fintype α] [DecidableEq α] [m0 : MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (Q : Matrix α α ℝ) (actor : α → ι) (𝒢 : ι → MeasurableSpace Ω) (b : Ω → α → ℝ) (c : Ω → ℝ)»
        If
          Assert «Q.PosDef»
          If
            For every «i»
              Assert «𝒢 i ≤ m0»
            If
              Assert «MemLp b 2 μ»
              If
                Assert «Integrable c μ»
                Let «xstar : Ω → α → ℝ := fun ω => Q⁻¹ *ᵥ b ω»
                  Let «S := policySpace μ actor 𝒢»
                    Both
                      Assert «IsClosedSubspace μ S»
                      Both
                        There exists «p»
                          Assert «IsQProjection μ Q S xstar p»
                        For every «p»
                          If
                            Assert «IsQProjection μ Q S xstar p»
                            Both
                              For every «u ∈ S»
                                Assert «expectedCost μ Q b c p ≤ expectedCost μ Q b c u»
                              Both
                                For every «u ∈ S»
                                  If
                                    Assert «expectedCost μ Q b c u ≤ expectedCost μ Q b c p»
                                    Assert «u =ᵐ[μ] p»
                                Assert «sigmaRegret μ Q actor xstar 𝒢 = 1 / 2 * qNormSq μ Q (xstar - p)»
      For every «{ι κ α Ω : Type} [Fintype κ] [Fintype α] [MeasurableSpace Ω] (M : Model ι κ α) (μ : Measure Ω) (r : ℕ∞) (snap now : Ω → κ → ℝ)»
        Assert «M.R μ r snap now = sigmaRegret μ M.Q M.actor (M.target now) (fun i => MeasurableSpace.comap (M.obs r snap i) inferInstance)»

</details>

## [cor:conditional_normal_equations](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/technical-appendices-v3.tex#L220)

**Partial only.**

Separate formula exercise with parameters q u s b

((q times u) plus s) equals b

Scalar component only. The matrix blocks, sum of conditional expectations, stationarity equivalence, sufficiency, heterogeneous information caveat and common-information reduction require the actual team model.

<details><summary>Reverse outline of TinaV2.C02.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C02.lean)

    For every «{ι α Ω : Type} [Fintype α] [DecidableEq α] [DecidableEq ι] [m0 : MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ] (Q : Matrix α α ℝ) (actor : α → ι) (𝒢 : ι → MeasurableSpace Ω) (b : Ω → α → ℝ) (c : Ω → ℝ)»
      If
        Assert «Q.PosDef»
        If
          For every «i»
            Assert «𝒢 i ≤ m0»
          If
            Assert «MemLp b 2 μ»
            If
              Assert «Integrable c μ»
              Let «xstar : Ω → α → ℝ := fun ω => Q⁻¹ *ᵥ b ω»
                Let «S := policySpace μ actor 𝒢»
                  Both
                    For every «p»
                      If
                        Assert «IsQProjection μ Q S xstar p»
                        Assert «NormalEquations μ Q actor 𝒢 b p»
                    Both
                      For every «u ∈ S»
                        If
                          Assert «NormalEquations μ Q actor 𝒢 b u»
                          Both
                            For every «v ∈ S»
                              Assert «expectedCost μ Q b c u ≤ expectedCost μ Q b c v»
                            For every «v ∈ S»
                              If
                                Assert «expectedCost μ Q b c v ≤ expectedCost μ Q b c u»
                                Assert «v =ᵐ[μ] u»
                      For every «u ∈ S»
                        Equivalent
                          Assert «NormalEquations μ Q actor 𝒢 b u»
                          Assert «BlockNormalEquations μ Q actor 𝒢 b u»

</details>

<details><summary>Reverse outline of TinaV2.C03.Statement</summary>

[Original declaration](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/papers/arxiv-v3/lean/TinaV2/Statements/C03.lean)

    For every «{ι α Ω O : Type} [Fintype α] [DecidableEq α] [MeasurableSpace Ω] [MeasurableSpace O] (μ : Measure Ω) [IsProbabilityMeasure μ] (Q : Matrix α α ℝ) (actor : α → ι) (Z : Ω → O) (b : Ω → α → ℝ) (c : Ω → ℝ)»
      If
        Assert «Q.PosDef»
        If
          Assert «Measurable Z»
          If
            Assert «MemLp b 2 μ»
            If
              Assert «Integrable c μ»
              Let «xstar : Ω → α → ℝ := fun ω => Q⁻¹ *ᵥ b ω»
                Let «S := policySpace μ actor fun _ => MeasurableSpace.comap Z inferInstance»
                  Let «m : Ω → α → ℝ := μ[xstar | MeasurableSpace.comap Z inferInstance]»
                    Both
                      Assert «m ∈ S»
                      Both
                        For every «u ∈ S»
                          Assert «expectedCost μ Q b c m ≤ expectedCost μ Q b c u»
                        For every «u ∈ S»
                          If
                            Assert «expectedCost μ Q b c u ≤ expectedCost μ Q b c m»
                            Assert «u =ᵐ[μ] m»

</details>

## [prop:phase](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L209)

**Partial only.**

Separate formula exercise with parameters A B C d

    Let u be ((C minus (root of ((square of C) minus (A times B)))) divided by (greaterOf A
        and B)) (d equals (u divided by (1 plus u)))

Negative persistence threshold only. Need positive and independent branches, admissible source masses, word support and tie cases.

<details><summary>Reverse outline of BlockHierarchy.FirstChangeStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/FirstChangeStatement.lean)

    For every «m : BinaryModel»
      Both
        If
          Assert «0 < m.persistence»
          Let «d := (1-Real.sqrt (1-4*m.C))/2»
            Both
              For every «D»
                If
                  Assert «0 ≤ D»
                  If
                    Assert «D < d»
                    Assert «SupportAt m D (fun _ => True)»
              Assert «SupportAt m d (fun w => w.1 = w.2)»
        Both
          If
            Assert «m.persistence < 0»
            Let «u := (m.C-Real.sqrt (m.C^2-m.A*m.B))/max m.A m.B»
              Let «d := u/(1+u)»
                Both
                  For every «D»
                    If
                      Assert «0 ≤ D»
                      If
                        Assert «D < d»
                        Assert «SupportAt m D (fun _ => True)»
                  Assert «SupportAt m d (fun w => w.1 ≠ w.2 ∨ (w = (false,false) ∧ m.q < m.p) ∨ (w = (true,true) ∧ m.p < m.q))»
          If
            Assert «m.persistence = 0»
            For every «D»
              If
                Assert «0 ≤ D»
                If
                  Assert «D < min m.p m.q»
                  Assert «SupportAt m D (fun _ => True)»

</details>

## [thm:two](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L232)

**Partial only.**

Separate formula exercise with parameters D C S B h:function R

R equals (S times ((h at (B divided by S)) minus (h at ((D minus C) divided by S))))

Second rate branch in bits. h stands for binary entropy. Need support, variance, zero rate and channel optimality. Paper starts this branch strictly above the threshold, Lean also evaluates it at equality.

<details><summary>Reverse outline of BlockHierarchy.PersistentPairStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/ReducedPair/PaperStatement.lean)

    For every «m : BinaryModel»
      If
        Assert «0 < m.persistence»
        Let «r := (1-Real.sqrt (1-4*m.C))/2»
          Let «d₀ := min m.p m.q»
            Let «S := m.A+m.B»
              Both
                Assert «0 < r»
                Both
                  Assert «r < d₀»
                  Both
                    For every «D»
                      If
                        Assert «0 ≤ D»
                        If
                          Assert «D ≤ r»
                          Let «u := D/(1-D)»
                            Let «Z := fun x => (1+u)^2*m.source x»
                              Both
                                Assert «RateAt m.source D ((-mean m.source (fun x => Real.log (m.source x))-2*binaryEntropyNats D)/Real.log 2)»
                                Both
                                  Assert «GibbsPoint m.source (PairChannel.prior m.A m.B m.C u) D u Z»
                                  Assert «tiltedVariance m.source D u Z = variance m.source (fun x => -logTwo (m.source x))»
                    Both
                      For every «D»
                        If
                          Assert «r ≤ D»
                          If
                            Assert «D < d₀»
                            Let «δ := (D-m.C)/S»
                              Let «u := Real.sqrt (δ/(1-δ))»
                                Both
                                  Assert «RateAt m.source D (S*(binaryEntropyNats (m.B/S)-binaryEntropyNats δ)/Real.log 2)»
                                  Both
                                    Assert «GibbsPoint m.source (ReducedPair.prior m.A m.B u) D u (ReducedPair.Z m.A m.B u)»
                                    Both
                                      For every «w»
                                        Equivalent
                                          Assert «0 < ReducedPair.prior m.A m.B u w»
                                          Assert «w.1=w.2»
                                      Both
                                        For every «t J»
                                          If
                                            Assert «MinimizesAt m.source t J D»
                                            Assert «t=ReducedPair.prior m.A m.B u»
                                        Assert «tiltedVariance m.source D u (ReducedPair.Z m.A m.B u) = ReducedPair.classVariance m.A m.B m.C (-logTwo (m.A*(1+u^2)/S)) (-logTwo u) (-logTwo (m.B*(1+u^2)/S))»
                      Both
                        For every «D»
                          If
                            Assert «d₀ ≤ D»
                            Both
                              Assert «RateAt m.source D 0»
                              Both
                                Assert «GibbsPoint m.source (pointMass (majorityWord m)) D 1 (fun _ => 1)»
                                Assert «tiltedVariance m.source D 1 (fun _ => 1) = 0»
                        If
                          Assert «m.p ≠ m.q»
                          For every «t L»
                            If
                              For every «x y»
                                Assert «0 ≤ L x y»
                              If
                                For every «x»
                                  Assert «∑ y, L x y=m.source x»
                                If
                                  For every «y»
                                    Assert «∑ x, L x y=t y»
                                  If
                                    Assert «jointCost L ≤ 2*d₀»
                                    If
                                      Assert «Channel.info m.source t L=0»
                                      Assert «t=pointMass (majorityWord m)»

</details>

## [thm:three](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L287)

**Partial only.**

Separate formula exercise with parameters D u s S

    (3 times D) equals ((s plus (u divided by (1 plus u))) plus (S times ((u times (1 plus
              (2 times u))) divided by ((1 plus u) plus (square of u)))))

Middle distortion equation with s=s₂ and S=S₀₁. Need unique root interval, word classes, support changes, normalizers and rate/variance across all branches.

<details><summary>Reverse outline of BlockHierarchy.PairVariance.ThreeFullStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/PairVariance/ThreeStatement.lean)

    Both
      Assert «Three.ThreeSymbolStatement»
      Assert «ThreeDisplayStatement»

</details>

<details><summary>Reverse outline of BlockHierarchy.Three.ThreeSymbolStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/Three/PaperStatement.lean)

    For every «p : ℝ»
      If
        Assert «0 < p»
        If
          Assert «p < 1/2»
          Let «s0 := (1-p)^2»
            Let «s1 := 2*p*(1-p)»
              Let «S := s0+s1»
                Both
                  Both
                    Assert «0 < criticalD p»
                    Both
                      Assert «criticalD p < secondD p»
                      Both
                        Assert «secondD p < 1/2»
                        Both
                          Assert «0 < firstU p»
                          Both
                            Assert «firstU p < secondU p»
                            Assert «secondU p < 1»
                  Both
                    For every «a b : ℝ»
                      If
                        Assert «0 ≤ a»
                        If
                          Assert «a < b»
                          Both
                            Assert «middleCost p a < middleCost p b»
                            Assert «constantCost p a < constantCost p b»
                    Both
                      For every «D u : ℝ»
                        If
                          Assert «0 ≤ u»
                          Both
                            Equivalent
                              Assert «3*D=middleCost p u»
                              Assert «(3*D-p^2)*(1+u)*(1+u+u^2) = u*(1+u+u^2)+(1-p^2)*u*(1+2*u)*(1+u)»
                            Equivalent
                              Assert «3*D=constantCost p u»
                              Assert «3*D*(1+u^3) = s0*3*u^3 + (1-s0)*(1+2*u)*(1-u+u^2)»
                      Both
                        For every «D : ℝ»
                          If
                            Assert «0 ≤ D»
                            If
                              Assert «D ≤ criticalD p»
                              Let «u := D/(1-D)»
                                Let «q := fullPrior p D»
                                  Both
                                    For every «y»
                                      Equivalent
                                        Assert «0 < q y»
                                        Either
                                          Assert «flips y < 2»
                                          Assert «D < criticalD p»
                                    Both
                                      Assert «supportSize q = (if D < criticalD p then 8 else 6)»
                                      Assert «PaperPoint p D u q (fun x => (1+u)^3*markov p x) (1+2*binaryEntropy p-3*binaryEntropy D) (2*nu p)»
                        Both
                          For every «D : ℝ»
                            If
                              Assert «criticalD p < D»
                              If
                                Assert «D < secondD p»
                                There exists «u ∈ Set.Ioo (firstU p) (secondU p)»
                                  Both
                                    Assert «middleCost p u=3*D»
                                    Both
                                      For every «v ∈ Set.Ioo (firstU p) (secondU p)»
                                        If
                                          Assert «middleCost p v=3*D»
                                          Assert «v=u»
                                      Let «q := sixPrior p u»
                                        Let «a := s0*middleH u/S»
                                          Let «b := s1*middleH u/(2*S)»
                                            Let «c := beta u»
                                              Both
                                                For every «y»
                                                  Equivalent
                                                    Assert «0 < q y»
                                                    Assert «flips y < 2»
                                                Both
                                                  Assert «supportSize q=6»
                                                  Assert «PaperPoint p D u q (classValue a b c) (3*D*logTwo u-classMean p (logTwo a) (logTwo b) (logTwo c)) (classVariance p (-logTwo a) (-logTwo b) (-logTwo c))»
                          For every «D : ℝ»
                            If
                              Assert «secondD p ≤ D»
                              If
                                Assert «D < 1/2»
                                There exists «u ∈ Set.Ico (secondU p) 1»
                                  Both
                                    Assert «constantCost p u=3*D»
                                    Both
                                      For every «v ∈ Set.Ico (secondU p) 1»
                                        If
                                          Assert «constantCost p v=3*D»
                                          Assert «v=u»
                                      Let «q := prior 1 0 0»
                                        Let «a := alpha u»
                                          Let «b := beta u»
                                            Both
                                              For every «y»
                                                Assert «q y=(if flips y=0 then 1/2 else 0)»
                                              Both
                                                Assert «supportSize q=2»
                                                Both
                                                  Assert «PaperPoint p D u q (classValue a b b) (3*D*logTwo u-classMean p (logTwo a) (logTwo b) (logTwo b)) (classVariance p (-logTwo a) (-logTwo b) (-logTwo b))»
                                                  Assert «tilted p (3*D) u (classValue a b b)=s0*(1-s0)*logTwo (a/b)^2»

</details>

<details><summary>Reverse outline of BlockHierarchy.PairVariance.ThreeDisplayStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/PairVariance/Statement.lean)

    For every «(p D u : ℝ) (Z : Fin 3 → ℝ)»
      If
        For every «i»
          Assert «0 < Z i»
        Assert «Three.tilted p (3*D) u (Three.classValue (Z 0) (Z 1) (Z 2))=pairSum (threeWeights p) Z»

</details>

## [thm:four](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L345)

**Partial only.**

Separate formula exercise with parameters w s e L k

w equals (greaterOf ((s divided by e) minus (L divided by k)) and 0)

One class mass. Missing sorted group optimization, empty groups, parity endpoint rules, derivative, distortion, rate, variance and entry or exit thresholds.

<details><summary>Reverse outline of BlockHierarchy.PairVariance.FourFullStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/PairVariance/FourStatement.lean)

    Both
      Assert «Four.FourSymbolStatement»
      Assert «FourDisplayStatement»

</details>

<details><summary>Reverse outline of BlockHierarchy.Four.FourSymbolStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/Four/PaperStatement.lean)

    For every «p : ℝ»
      If
        Assert «0 < p»
        If
          Assert «p < 1/2»
          Both
            For every «i j»
              If
                Assert «i≤j»
                If
                  Assert «j<4»
                  Assert «evenS p j ≤ evenS p i»
            Both
              For every «i j»
                If
                  Assert «i≤j»
                  If
                    Assert «j<2»
                    Assert «oddS p j ≤ oddS p i»
              There exists «(w : ℝ → ℝ → Class → ℝ) (e o : ℝ → ℝ → ℝ)»
                Both
                  For every «u ∈ Ioo (0:ℝ) 1»
                    For every «θ ∈ Icc (0:ℝ) 1»
                      Assert «PaperAllocation p u θ (e u θ) (o u θ) (w u θ)»
                  Both
                    For every «u ∈ Ioo (0:ℝ) 1»
                      Assert «PaperParity p u (w u) (e u) (o u)»
                    Both
                      For every «D ∈ Ioo (0:ℝ) (1/2)»
                        There exists «u ∈ Ioo (0:ℝ) 1»
                          There exists «θ ∈ Icc (0:ℝ) 1»
                            Both
                              Assert «ParityChoice (fun t => paritySlope u (ratio p u (w u t)) (e u t) (o u t)) θ»
                              Assert «PaperPoint p D u (w u θ)»
                      Assert «PaperThresholds p»

</details>

<details><summary>Reverse outline of BlockHierarchy.PairVariance.FourDisplayStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/PairVariance/Statement.lean)

    For every «(p D u : ℝ) (w : Four.Class → ℝ)»
      If
        Assert «0<u»
        If
          For every «i»
            Assert «0≤w i»
          If
            Assert «(∑ i, w i)=1»
            Assert «variance (Four.source p) (fun x => 4*D*logTwo u-logTwo (Four.Z u w (Four.orbit x))) = pairSum (Four.sourceClasses p) (Four.Z u w)»

</details>

## [prop:rec](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L419)

**Partial only.**

Separate formula exercise with parameters h z p H

(h is below z) implies (H equals (p times ((1 minus (z times h)) divided by (z minus h))))

Single enabled step with p denoting persistence. The Lean claim requires every earlier step enabled. Need maximum over positive prefixes, feasibility and decreasing thresholds. Never iterate by restarting after failure.

<details><summary>Reverse outline of BlockHierarchy.Recurrence.RecurrenceStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/RecurrenceStatement.lean)

    For every «p : ℝ»
      If
        Assert «0 < p»
        If
          Assert «p < 1/2»
          Let «ρ := 1-2*p»
            Both
              For every «D : ℝ»
                If
                  Assert «0 < D»
                  If
                    Assert «D < 1/2»
                    Let «z := 1-2*D»
                      There exists «H : ℕ → ℝ»
                        Both
                          For every «n»
                            Assert «MaximumAt p z n (H n)»
                          Both
                            Assert «H 0=0»
                            Both
                              For every «n»
                                If
                                  For every «j ≤ n»
                                    Assert «H j < z»
                                  Assert «H (n+1)=peak ρ z (H n)»
                              Both
                                For every «n»
                                  Equivalent
                                    Assert «BackwardFeasible p D (n+1)»
                                    Assert «InverseNonnegative p z (n+1)»
                                For every «n»
                                  Equivalent
                                    Assert «BackwardFeasible p D (n+1)»
                                    Both
                                      For every «j<n»
                                        Assert «H j < z»
                                      Assert «H n ≤ z»
              Both
                Assert «grayD p=(1-Real.sqrt (1-(p/(1-p))^2))/2»
                There exists «d : ℕ → ℝ»
                  Both
                    For every «n»
                      Both
                        Assert «0 ≤ d n»
                        Assert «d n ≤ 1/2»
                    Both
                      Assert «Antitone d»
                      Both
                        For every «n D»
                          If
                            Assert «0 < D»
                            If
                              Assert «D < 1/2»
                              Equivalent
                                Assert «BackwardFeasible p D (n+1)»
                                Assert «D ≤ d n»
                        Assert «Filter.Tendsto d Filter.atTop (nhds (grayD p))»

</details>

## [thm:varentropy](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L444)

**Partial only.**

Separate formula exercise with parameters s g p v

v equals (s plus ((2 times g) divided by (1 minus p)))

Limiting variance formula with s=edge variance and p=persistence. Need path laws, lagged sums, full support, asymptotics and remainder.

<details><summary>Reverse outline of BlockHierarchy.Varentropy.FiniteBlockVarentropyStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/Varentropy/Statement.lean)

    For every «m : BinaryModel»
      Both
        For every «n (w : Bits (n+1))»
          Assert «-logTwo (pathLaw m n w)=B m w.1+edgeSum m w.1 n w.2»
        Both
          For every «n»
            Assert «blockVariance m n=finiteFormula m n»
          Both
            For every «n D q»
              If
                Assert «BackwardPoint m n D q»
                Assert «tiltedVariance m n D q=blockVariance m n»
            Both
              Assert «Tendsto (fun n : ℕ => blockVariance m n/((n:ℝ)+1)) atTop (𝓝 (limitingVariance m))»
              If
                Assert «0 < |m.persistence|»
                If
                  Assert «|m.persistence| < 1»
                  Assert «(fun n : ℕ => blockVariance m n/((n:ℝ)+1)-limitingVariance m-correction m/((n:ℝ)+1)) =O[atTop] (fun n : ℕ => |m.persistence|^n/((n:ℝ)+1))»

</details>

## [conj:hier](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L489)

**Open conjecture without a locked target.**

Separate formula exercise with parameters R V n Q x

x equals (R plus ((root of (V divided by n)) times Q))

Leading approximation only. No locked target. Need operational coding rate, differentiability, Gaussian quantile and little-o remainder. This conjecture stays open.

## [lem:cut](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L518)

**Partial only.**

Separate formula exercise with parameters P:law J:function L:function R:function p

    (expectation of (Map x to (square of (((J at x) minus (L at x)) minus (R at x)))) under
      P) is at most p

Expected squared residual under a finite law on encoded outcomes. Need the true adjacent-word law, optimal scores, independence and the common multiplier.

<details><summary>Reverse outline of BlockHierarchy.Cut.OneCutStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/Cut/Statement.lean)

    For every «(p τ : ℝ)»
      If
        Assert «0 < p»
        If
          Assert «p < 1/2»
          If
            Assert «0 ≤ τ»
            For every «(i j : ℕ) (qL : Word i → ℝ) (qR : Word j → ℝ) (qJ : Word i × Word j → ℝ)»
              If
                Assert «Optimal (mass p i) τ (distance i) qL»
                If
                  Assert «Optimal (mass p j) τ (distance j) qR»
                  If
                    Assert «Optimal (adjacent p i j) τ (jointDistance i j) qJ»
                    Let «L := score τ (distance i) qL»
                      Let «R := score τ (distance j) qR»
                        Let «J := score τ (jointDistance i j) qJ»
                          Both
                            Assert «IndependentScores p L R»
                            Assert «mean (adjacent p i j) (fun w => (J w - L w.1 - R w.2)^2) ≤ 1-2*p»

</details>

## [thm:common](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L525)

**Partial only.**

Separate formula exercise with parameters x y p k

    (magnitude of (x minus y)) is at most ((1 plus (root of 2)) times (root of (p divided by
          k)))

Finite-size bound, p denotes persistence and k a positive block length. Missing optimal marginals, continuous limiting curve, differentiability, positivity and convergence.

<details><summary>Reverse outline of BlockHierarchy.VarianceLimit.VarianceLimitStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/VarianceLimit/Statement.lean)

    For every «p : ℝ»
      If
        Assert «0<p»
        If
          Assert «p<1/2»
          There exists «ω : ℝ → ℝ»
            Both
              Assert «ContinuousOn ω (Set.Ici 0)»
              Both
                Assert «ω 0=0»
                Both
                  For every «τ»
                    If
                      Assert «0<τ»
                      Assert «0<ω τ»
                  Both
                    For every «τ»
                      If
                        Assert «0≤τ»
                        For every «n (q : Word n → ℝ)»
                          If
                            Assert «Optimal (mass p n) τ (distance n) q»
                            Assert «|omegaAt p τ n q-ω τ| ≤ (1+Real.sqrt 2)*Real.sqrt ((1-2*p)/((n:ℝ)+1))»
                    For every «D : ℝ»
                      If
                        Assert «0<D»
                        If
                          Assert «D<1/2»
                          Both
                            Assert «Tendsto (fun n : ℕ => constrainedRate p n D) atTop (𝓝 (rateBits p D))»
                            For every «dR : ℝ»
                              If
                                Assert «HasDerivAt (rateBits p) dR D»
                                Let «τD := -(Real.log 2)*dR»
                                  Both
                                    Assert «0<(ω τD)^2/(Real.log 2)^2»
                                    Both
                                      For every «n»
                                        There exists «τ»
                                          Assert «MaximizingSlope p D n τ»
                                      For every «(T : ℕ → ℝ) (q : (n : ℕ) → Word n → ℝ)»
                                        If
                                          For every «n»
                                            Assert «MaximizingSlope p D n (T n)»
                                          If
                                            For every «n»
                                              Assert «Optimal (mass p n) (T n) (distance n) (q n)»
                                            Assert «Tendsto (fun n => (omegaAt p (T n) n (q n))^2/(Real.log 2)^2) atTop (𝓝 ((ω τD)^2/(Real.log 2)^2))»

</details>

## [cor:positive](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L550)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### Positive

    There exists real W ((0 is below W) and ((((((1 minus (2 times p)) times (root of (p
                    times (1 minus p)))) divided by 2) times (fourthPower of ((2 times (log
                    of (cosh of (t divided by 2)))) divided by t))) is at most W) and (W is
          in Limits)))

Lean context and dictionary

    ∀ p τ : ℝ, 0 < p → p < 1/2 → 0 < τ →
    p := p
    t := τ
    Limits := fun W => ∀ q : (n : ℕ) → Word n → ℝ,
            (∀ n, Optimal (mass p n) τ (distance n) (q n)) →
            Tendsto (fun n => VarianceLimit.omegaAt p τ n (q n)) atTop (𝓝 W)

Separate formula exercise with parameters p t W

    ((((1 minus (2 times p)) times (root of (p times (1 minus p)))) divided by 2) times
      (fourthPower of ((2 times (log of (cosh of (t divided by 2)))) divided by t))) is at
    most W

Lower bound with persistence expanded. Need 0<p<1/2, positive multiplier, actual deviation limit for all optimal families and its existence.

<details><summary>Reverse outline of BlockHierarchy.VarianceLimit.QuantitativePositivityStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/VarianceLimit/PositiveStatement.lean)

    For every «p τ : ℝ»
      If
        Assert «0<p»
        If
          Assert «p<1/2»
          If
            Assert «0<τ»
            There exists «W : ℝ»
              Both
                Assert «0<W»
                Both
                  Assert «((1-2*p)*Real.sqrt (p*(1-p))/2)*(endpointLower τ)^4 ≤ W»
                  For every «q : (n : ℕ) → Word n → ℝ»
                    If
                      For every «n»
                        Assert «Optimal (mass p n) τ (distance n) (q n)»
                      Assert «Tendsto (fun n => omegaAt p τ n (q n)) atTop (𝓝 W)»

</details>

## [prop:converse](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L590)

**CME with Lean context.** Read the binders and dictionary together with the formula.

### Lower

    Gap has liminf at least ((root of ((p times (1 minus p)) times (square of ((log of ((1
                    minus p) divided by p)) divided by (log of 2))))) times Q)

Lean context and dictionary

    ∀ p D ε : ℝ, 0<p → p<1/2 → 0<D → D≤Recurrence.grayD p → 0<ε → ε<1 →
    p := p
    Q := Converse.upperQuantile ε
    Gap := fun n : ℕ => Real.sqrt ((n:ℝ)+1)*
            (Converse.operationalRate p D ε n-VarianceLimit.rateBits p D)

Separate formula exercise with parameters p Q x

    ((root of ((p times (1 minus p)) times (square of ((log of ((1 minus p) divided by p))
              divided by (log of 2))))) times Q) is at most x

x represents a finite liminf only. The actual eventual-bound formulation also allows infinity. Missing coding distributions, quantile definition, parameter range and asymptotic quantifiers.

<details><summary>Reverse outline of BlockHierarchy.Converse.LowDistortionConverseStatement</summary>

[Original declaration](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/lean/BlockHierarchy/Converse/Statement.lean)

    For every «p D ε : ℝ»
      If
        Assert «0<p»
        If
          Assert «p<1/2»
          If
            Assert «0<D»
            If
              Assert «D≤Recurrence.grayD p»
              If
                Assert «0<ε»
                If
                  Assert «ε<1»
                  For every «a : ℝ»
                    If
                      Assert «a<Real.sqrt (sourceDispersion p)*upperQuantile ε»
                      Eventually «n : ℕ in atTop»
                        Assert «a<Real.sqrt ((n:ℝ)+1)* (operationalRate p D ε n-VarianceLimit.rateBits p D)»

</details>
