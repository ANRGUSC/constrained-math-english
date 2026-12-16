import RosettaMath

open RosettaMath
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000

def continuityText :=
  "( For every function f ( For every real x ( ( f is continuous at x ) implies ( f tends to ( f at x ) at x ) ) ) )"

def continuityTarget := ∀ (f : MapR) (x : ℝ), continuousAt f x → limitAt f x (f x)

theorem continuityReading : denotes continuityText continuityTarget :=
  (check_iff _ _).mp (by rfl)

theorem continuityProof : continuityTarget := by
  intro f x hc ε hε
  obtain ⟨δ,hδ,bound⟩ := hc ε hε
  exact ⟨δ,hδ,fun y _ hy => bound y hy⟩

/-- The truth of the fixed target transfers to every certified reading. -/
theorem anyReadingTrue {P : Prop} (h : denotes continuityText P) : P :=
  uniqueMeaning continuityReading h ▸ continuityProof

theorem expectationOne (p : Law) : expectation p (fun _ => 1) = 1 := by
  simpa [expectation] using p.normalized

theorem probabilityOfEverything (p : Law) : probability p (fun _ => True) = 1 := by
  simpa [probability] using expectationOne p

theorem minimumFeasible : ∀ (f : MapR) (S : Region) (x : ℝ), minimumOn x f S → S x :=
  fun _ _ _ h => h.1

example : denotes
    "( For every function f ( For every set S ( For every real x ( ( x minimizes f on S ) implies ( x is in S ) ) ) ) )"
    (∀ (f : MapR) (S : Region) (x : ℝ), minimumOn x f S → S x) :=
  (check_iff _ _).mp (by rfl)

#print axioms unambiguous
#print axioms check_iff
#print axioms anyReadingTrue
