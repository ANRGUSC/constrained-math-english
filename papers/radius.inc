import RosettaMath.Research
open RosettaMath.Research Real Set
set_option maxHeartbeats 8000000
set_option maxRecDepth 32000
noncomputable section

def radiusText := "For every real a (For every real l (For every real v (For every real T ((0 is below a) implies ((a is below 1) implies ((0 is below l) implies ((0 is below v) implies ((0 is below T) implies (Let G be (Map r to ((1 minus (a times (exponential of (((negative of 2) times r) divided by l)))) times (exponential of (((negative of 2) times (r divided by v)) divided by T)))) (Let b be (a times (1 plus ((v times T) divided by l))) (Let x be ((l divided by 2) times (greaterOf (log of b) and 0)) ((For every real r ((0 is at most r) implies ((r differs from x) implies ((G at r) is below (G at x))))) and (((0 is below x) iff (1 is below b)) and (For every real D ((0 is at most D) implies (Let c be (lesserOf D and x) (For every real r ((r is in (closed interval 0 to D)) implies ((r differs from c) implies ((G at r) is below (G at c)))))))))))))))))))))"
def gain {ρ : Type} (η τ : ρ → ℝ) (T : ℝ) (r : ρ) : ℝ :=
  (1 - η r) * exp (-2 * τ r / T)

def expRadius (η0 ℓc v T : ℝ) : ℝ := ℓc / 2 * max (log (η0 * (1 + v * T / ℓc))) 0

def Statement : Prop :=
  ∀ (η0 ℓc v T : ℝ), 0 < η0 → η0 < 1 → 0 < ℓc → 0 < v → 0 < T →
    let G : ℝ → ℝ := gain (fun r => η0 * exp (-2 * r / ℓc)) (fun r => r / v) T
    let rstar := expRadius η0 ℓc v T
    (∀ r, 0 ≤ r → r ≠ rstar → G r < G rstar) ∧
    (0 < rstar ↔ 1 < η0 * (1 + v * T / ℓc)) ∧
    (∀ D, 0 ≤ D → ∀ r ∈ Icc 0 D, r ≠ min D rstar → G r < G (min D rstar))
