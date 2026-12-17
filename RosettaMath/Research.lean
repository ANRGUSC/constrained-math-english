import RosettaMath.Layout
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.ContDiff.Defs

/- Optional research vocabulary. No user-supplied tactics or Lean fragments. -/
namespace RosettaMath.Research
noncomputable section
open RosettaMath.Part

def fresh (Γ : Context) (x : String) :=
  !x.toList.isEmpty && x.toList.all Char.isAlpha && !Γ.any (·.1 == x)

def extra (get : Part → Option Term) (xs : List Part) : Option Term := do
  match xs with
  | [a, w "has", w "liminf", w "at", w "least", b] =>
    let .seq u ← get a | none
    let .real x ← get b | none
    return .claim fun e => ∀ y : ℝ, y < x e →
      Filter.Eventually (fun n => y < u e n) Filter.atTop
  | [a, w "tends", w "to", b] =>
    let .seq u ← get a | none
    let .real x ← get b | none
    return .claim fun e => Filter.Tendsto (u e) Filter.atTop (nhds (x e))
  | [a, w "is", w "nonincreasing"] =>
    let .seq u ← get a | none
    return .claim fun e => Antitone (u e)
  | [w op, w "of", a] =>
    if op == "complement" then return ← clause get xs
    let .real x ← get a | none
    match op with
    | "exponential" => return .real fun e => Real.exp (x e)
    | "log" => return .real fun e => Real.log (x e)
    | "cosh" => return .real fun e => Real.cosh (x e)
    | "root" => return .real fun e => Real.sqrt (x e)
    | "negative" => return .real fun e => - x e
    | "magnitude" => return .real fun e => |x e|
    | "square" => return .real fun e => x e ^ 2
    | "fourthPower" => return .real fun e => x e ^ 4
    | _ => clause get xs
  | [a, w "divided", w "by", b] =>
    let .real x ← get a | none
    let .real y ← get b | none
    return .real fun e => x e / y e
  | [w op, a, w "and", b] =>
    let .real x ← get a | none
    let .real y ← get b | none
    match op with
    | "lesserOf" => return .real fun e => min (x e) (y e)
    | "greaterOf" => return .real fun e => max (x e) (y e)
    | _ => none
  | [w kind, w "interval", a, w "to", b] =>
    let .real x ← get a | none
    let .real y ← get b | none
    match kind with
    | "closed" => return .region fun e t => t ∈ Set.Icc (x e) (y e)
    | "open" => return .region fun e t => t ∈ Set.Ioo (x e) (y e)
    | _ => none
  | [w "derivative", w "of", a, w "at", b] =>
    let .fn f ← get a | none
    let .real x ← get b | none
    return .real fun e => deriv (f e) (x e)
  | [w "derivative", w "of", a, w "within", b, w "at", c] =>
    let .fn f ← get a | none
    let .region s ← get b | none
    let .real x ← get c | none
    return .real fun e => derivWithin (f e) (setOf (s e)) (x e)
  | [a,w "is",w "C1",w "on",b] =>
    let .fn f ← get a | none
    let .region s ← get b | none
    return .claim fun e => ContDiffOn ℝ 1 (f e) (setOf (s e))
  | [a,w "differs",w "from",b] =>
    let .real x ← get a | none
    let .real y ← get b | none
    return .claim fun e => x e ≠ y e
  | [a,w "uniquely",w "maximizes",b,w "on",c] =>
    let .real x ← get a | none
    let .fn f ← get b | none
    let .region s ← get c | none
    return .claim fun e => s e (x e) ∧ ∀ y, s e y → y ≠ x e → f e y < f e (x e)
  | _ => clause get xs

def interpret : Nat → Context → Phrase → Option Term
  | 0, _, _ => none
  | n+1, Γ, p => do
    let get : Part → Option Term := fun
      | w "nonnegatives" => some (.region fun _ t => 0 ≤ t)
      | w x => lookup Γ x
      | g b => interpret n Γ b
    match parts p with
    | [w "For", w "every", w k, w x, g b] =>
      bindAs false k x Γ (fun Δ => interpret n Δ b)
    | [w "There", w "exists", w k, w x, g b] =>
      bindAs true k x Γ (fun Δ => interpret n Δ b)
    | [w "Let", w x, w "be", a, g b] =>
      guard (fresh Γ x && x != "nonnegatives")
      let v ← get a
      interpret n ((x,v)::Γ) b
    | [w "Map", w x, w "to", a] =>
      guard (fresh Γ x && x.toList.length == 1)
      let Δ := (x, Term.real fun e => e.real x)::Γ
      let .real f ← (match a with
        | g b => interpret n Δ b
        | w y => lookup Δ y) | none
      return .fn fun e y => f {e with real := put e.real x y}
    | xs => extra get xs

def meaning (p : Phrase) : Option Prop := do
  let .claim f ← interpret p.chars.length [] p | none
  return f {}

def check (s : String) : Option Prop := do
  let p ← parse (normalize s)
  guard (p.ok && render p == normalize s)
  meaning p

def denotes (s : String) (P : Prop) :=
  ∃ p : Phrase, p.clean ∧ render p = normalize s ∧ meaning p = some P

theorem check_iff (s : String) (P : Prop) : check s = some P ↔ denotes s P := by
  constructor
  · unfold check
    cases h : parse (normalize s) with
    | none => simp
    | some p =>
      by_cases good : p.ok = true ∧ render p = normalize s
      · intro he
        exact ⟨p, (clean_iff p).mp good.1, good.2, by simpa [guard,good.1,good.2] using he⟩
      · simp [guard,good]
  · rintro ⟨p,hp,he,hm⟩
    simp [check, ← he, roundTrip p hp, (clean_iff p).mpr hp, hm]

theorem unique {s : String} {P Q : Prop} (a : denotes s P) (b : denotes s Q) : P = Q :=
  Option.some.inj (((check_iff _ _).mpr a).symm.trans ((check_iff _ _).mpr b))

end
end RosettaMath.Research

namespace RosettaMath.Research

/-- Exact canonical receipts can be checked by providing a tree instead of computing a parse. -/
def Exact (s : String) (P : Prop) :=
  ∃ p : Phrase, p.clean ∧ render p = s ∧ meaning p = some P

theorem exact_unique {s : String} {P Q : Prop} (a : Exact s P) (b : Exact s Q) : P = Q := by
  obtain ⟨p,hp,e,h⟩ := a
  obtain ⟨q,hq,f,k⟩ := b
  cases unambiguous hp hq (e.trans f.symm)
  exact Option.some.inj (h.symm.trans k)

theorem compact_exact (s : String) (P : Prop) : check s = some P ↔ Exact (normalize s) P :=
  check_iff s P

end RosettaMath.Research

namespace RosettaMath.Research

/-- Open formulas take their values and sorts from an explicit review context.
No universal closure of a numerical identity with free parameters is implied. -/
noncomputable def openMeaning (Γ : Context) (p : Phrase) : Option Prop := do
  let .claim f ← interpret p.chars.length Γ p | none
  return f {}

def Clause (Γ : Context) (s : String) (P : Prop) :=
  ∃ p : Phrase, p.clean ∧ render p = s ∧ openMeaning Γ p = some P

theorem clause_unique {Γ : Context} {s : String} {P Q : Prop}
    (a : Clause Γ s P) (b : Clause Γ s Q) : P = Q := by
  obtain ⟨p,hp,e,h⟩ := a
  obtain ⟨q,hq,f,k⟩ := b
  cases unambiguous hp hq (e.trans f.symm)
  exact Option.some.inj (h.symm.trans k)

end RosettaMath.Research
