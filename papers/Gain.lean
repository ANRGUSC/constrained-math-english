import RosettaMath.Research

/- The two radius translations compare gain. Relate both weak and strict
comparisons to regret without assuming anything outside the feasible set. -/
namespace Radius
variable {S : Set ℝ} {R G : ℝ → ℝ} {b x : ℝ}

theorem weak (pos : 0 < b) (model : ∀ r ∈ S, R r = b * (1 - G r)) (hx : x ∈ S) :
    (∀ y ∈ S, R x ≤ R y) ↔ (∀ y ∈ S, G y ≤ G x) := by
  apply forall_congr'
  intro y
  apply forall_congr'
  intro hy
  rw [model x hx, model y hy, mul_le_mul_iff_right₀ pos, sub_le_sub_iff_left]

theorem strict (pos : 0 < b) (model : ∀ r ∈ S, R r = b * (1 - G r)) (hx : x ∈ S) :
    (∀ y ∈ S, y ≠ x → R x < R y) ↔ (∀ y ∈ S, y ≠ x → G y < G x) := by
  apply forall_congr'
  intro y
  apply forall_congr'
  intro hy
  rw [model x hx, model y hy, mul_lt_mul_iff_right₀ pos, sub_lt_sub_iff_left]

theorem zeroBaseline :
    (∀ y : ℝ, 0 * (1 - (0 : ℝ)) ≤ 0 * (1 - y)) ∧ ¬ (∀ y : ℝ, y ≤ 0) := by
  exact ⟨by simp, fun h => not_le.mpr zero_lt_one (h 1)⟩

#print axioms weak
#print axioms strict
#print axioms zeroBaseline
end Radius
