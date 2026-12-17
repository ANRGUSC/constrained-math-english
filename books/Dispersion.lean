import Mathlib.Analysis.Asymptotics.Lemmas
import Mathlib.Analysis.Real.Sqrt

open Asymptotics Filter Topology

namespace CME

/-- Equivalence of the two ways of expressing the conjectured asymptotic
expansion. Here n counts transitions, so the sample size is n + 1. This
does not assume or establish a coding theorem. -/
theorem dispersionScaling (r : ℕ → ℝ) (R V q : ℝ) (hv : 0 ≤ V) :
    ((fun n : ℕ => r n - R - Real.sqrt (V/((n:ℝ)+1))*q)
      =o[atTop] (fun n => (Real.sqrt ((n:ℝ)+1))⁻¹)) ↔
    Tendsto (fun n : ℕ => Real.sqrt ((n:ℝ)+1) * (r n - R)) atTop
      (𝓝 (Real.sqrt V * q)) := by
  have nz (n : ℕ) : Real.sqrt ((n:ℝ)+1) ≠ 0 :=
    (Real.sqrt_pos.mpr (add_pos_of_nonneg_of_pos (Nat.cast_nonneg n) zero_lt_one)).ne'
  rw [isLittleO_iff_tendsto (fun n h => False.elim (inv_ne_zero (nz n) h))]
  have eq : (fun n : ℕ => (r n - R - Real.sqrt (V/((n:ℝ)+1))*q) /
              (Real.sqrt ((n:ℝ)+1))⁻¹) =
      (fun n : ℕ => Real.sqrt ((n:ℝ)+1) * (r n - R) - Real.sqrt V * q) := by
    funext n
    rw [div_inv_eq_mul, Real.sqrt_div hv, sub_mul, div_mul_eq_mul_div,
        div_mul_cancel₀ _ (nz n), mul_comm (r n - R)]
  rw [eq]
  have c : Tendsto (fun _ : ℕ => Real.sqrt V * q) atTop (𝓝 (Real.sqrt V * q)) :=
    tendsto_const_nhds
  constructor
  · intro h
    simpa only [sub_add_cancel, zero_add] using h.add c
  · intro h
    simpa only [sub_self] using h.sub c

#print axioms dispersionScaling
end CME
