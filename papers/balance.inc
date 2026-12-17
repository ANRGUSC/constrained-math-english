structure SmoothCurves (η τ : ℝ → ℝ) (D : ℝ) : Prop where
  D_pos : 0 < D
  τ_contDiffOn : ContDiffOn ℝ 1 τ (Icc 0 D)
  η_contDiffOn : ContDiffOn ℝ 1 η (Icc 0 D)
  τ_deriv_nonneg : ∀ r ∈ Icc 0 D, 0 ≤ derivWithin τ (Icc 0 D) r
  η_deriv_nonpos : ∀ r ∈ Icc 0 D, derivWithin η (Icc 0 D) r ≤ 0
  η_range : ∀ r ∈ Icc 0 D, 0 ≤ η r ∧ η r < 1

namespace Marginal
def Statement : Prop :=
  ∀ (η τ : ℝ → ℝ) (T D : ℝ), 0 < T → SmoothCurves η τ D →
    ∀ rstar ∈ Ioo 0 D, IsMaxOn (gain η τ T) (Icc 0 D) rstar →
      deriv (fun r => log (1 - η r)) rstar = 2 * deriv τ rstar / T

def expanded : Prop :=
  ∀ (η τ : ℝ → ℝ) (T D : ℝ), 0 < T → 0 < D →
    ContDiffOn ℝ 1 τ (Icc 0 D) → ContDiffOn ℝ 1 η (Icc 0 D) →
    (∀ r ∈ Icc 0 D, 0 ≤ derivWithin τ (Icc 0 D) r) →
    (∀ r ∈ Icc 0 D, derivWithin η (Icc 0 D) r ≤ 0) →
    (∀ r ∈ Icc 0 D, 0 ≤ η r ∧ η r < 1) →
    ∀ x ∈ Ioo 0 D, (x ∈ Icc 0 D ∧ ∀ y ∈ Icc 0 D, gain η τ T y ≤ gain η τ T x) →
      deriv (fun r => log (1 - η r)) x = 2 * deriv τ x / T

theorem bridge : expanded ↔ Statement := by
  constructor
  · intro h η τ T D hT a x hx mx
    exact h η τ T D hT a.D_pos a.τ_contDiffOn a.η_contDiffOn a.τ_deriv_nonneg
      a.η_deriv_nonpos a.η_range x hx ⟨⟨hx.1.le,hx.2.le⟩,isMaxOn_iff.mp mx⟩
  · intro h η τ T D hT hD c d e f g x hx mx
    exact h η τ T D hT ⟨hD,c,d,e,f,g⟩ x hx (isMaxOn_iff.mpr mx.2)
end Marginal
