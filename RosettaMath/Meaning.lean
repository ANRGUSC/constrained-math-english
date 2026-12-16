import RosettaMath.Syntax
import Mathlib.Basic.Real.Basic

namespace RosettaMath
noncomputable section
open Classical
abbrev Region := ℝ → Prop
abbrev MapR := ℝ → ℝ

/-- A finite law on the real line. Repeated outcomes add their masses. -/
structure Law where
  atoms : List (ℝ × ℝ)
  positive : ∀ a ∈ atoms, 0 ≤ a.2
  normalized : (atoms.map Prod.snd).sum = 1

def expectation (p : Law) (f : MapR) : ℝ :=
  (p.atoms.map fun a => a.2 * f a.1).sum

def probability (p : Law) (s : Region) : ℝ :=
  expectation p (fun x => if s x then 1 else 0)

def near (x y r : ℝ) := y - r < x ∧ x < y + r

def continuousAt (f : MapR) (x : ℝ) :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ y : ℝ, near y x δ → near (f y) (f x) ε

def limitAt (f : MapR) (x l : ℝ) :=
  ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ y : ℝ, y ≠ x → near y x δ → near (f y) l ε

def converges (u : ℕ → ℝ) (l : ℝ) :=
  ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n ≥ N, near (u n) l ε

def minimumOn (x : ℝ) (f : MapR) (s : Region) :=
  s x ∧ ∀ y, s y → f x ≤ f y

def maximumOn (x : ℝ) (f : MapR) (s : Region) :=
  s x ∧ ∀ y, s y → f y ≤ f x

def pointMass : Law := ⟨[(0,1)], by simp, by simp⟩

structure Env where
  real : String → ℝ := fun _ => 0
  region : String → Region := fun _ _ => False
  fn : String → MapR := fun _ => id
  law : String → Law := fun _ => pointMass
  seq : String → ℕ → ℝ := fun _ _ => 0

inductive Term where
  | real (r : Env → ℝ)
  | region (s : Env → Region)
  | fn (f : Env → MapR)
  | law (p : Env → Law)
  | seq (u : Env → ℕ → ℝ)
  | claim (p : Env → Prop)

abbrev Context := List (String × Term)

def quant {α : Type} (ex : Bool) (p : α → Prop) := if ex then ∃ x, p x else ∀ x, p x

def put {α : Type} (e : String → α) (x : String) (a : α) :=
  fun y => if y == x then a else e y

def bindAs (ex : Bool) (sort x : String) (Γ : Context)
    (body : Context → Option Term) : Option Term := do
  guard (x.toList.length == 1 && x.toList.all Char.isAlpha && !Γ.any (·.1 == x))
  let go := fun (v : Term) => body ((x,v) :: Γ)
  match sort with
  | "real" =>
    let .claim p ← go (.real fun e => e.real x) | none
    return .claim fun e => quant ex fun a => p {e with real := put e.real x a}
  | "function" =>
    let .claim p ← go (.fn fun e => e.fn x) | none
    return .claim fun e => quant ex fun a => p {e with fn := put e.fn x a}
  | "set" =>
    let .claim p ← go (.region fun e => e.region x) | none
    return .claim fun e => quant ex fun a => p {e with region := put e.region x a}
  | "law" =>
    let .claim p ← go (.law fun e => e.law x) | none
    return .claim fun e => quant ex fun a => p {e with law := put e.law x a}
  | "sequence" =>
    let .claim p ← go (.seq fun e => e.seq x) | none
    return .claim fun e => quant ex fun a => p {e with seq := put e.seq x a}
  | _ => none

inductive Part where
  | w (s : String)
  | g (p : Phrase)
open Part

def parts : Phrase → List Part
  | .stop => []
  | .word s r => w s :: parts r
  | .group i r => g i :: parts r

def lookup (Γ : Context) (x : String) : Option Term :=
  if !x.toList.isEmpty && x.toList.all Char.isDigit then
    let n : Nat := x.toList.foldl (fun n c => 10*n + (c.toNat - 48)) 0
    some (.real fun _ => (n : ℝ))
  else Γ.lookup x

def binary (op : String) (l r : Term) : Option Term :=
  match l, r with
  | .real a, .real b =>
    match op with
    | "plus" => some (.real fun e => a e + b e)
    | "minus" => some (.real fun e => a e - b e)
    | "times" => some (.real fun e => a e * b e)
    | "equals" => some (.claim fun e => a e = b e)
    | "below" => some (.claim fun e => a e < b e)
    | "le" => some (.claim fun e => a e ≤ b e)
    | _ => none
  | .claim p, .claim q =>
    match op with
    | "and" => some (.claim fun e => p e ∧ q e)
    | "or" => some (.claim fun e => p e ∨ q e)
    | "implies" => some (.claim fun e => p e → q e)
    | "iff" => some (.claim fun e => p e ↔ q e)
    | _ => none
  | .region a, .region b =>
    match op with
    | "union" => some (.region fun e x => a e x ∨ b e x)
    | "intersection" => some (.region fun e x => a e x ∧ b e x)
    | "contains" => some (.claim fun e => ∀ x, b e x → a e x)
    | "equals" => some (.claim fun e => a e = b e)
    | _ => none
  | .fn f, .real x =>
    if op == "at" then some (.real fun e => f e (x e)) else none
  | .fn f, .fn h =>
    if op == "after" then some (.fn fun e => f e ∘ h e) else none
  | _, _ => none

def clause (readPart : Part → Option Term) (ps : List Part) : Option Term := do
  match ps with
  | [w "not", a] =>
    let .claim p ← readPart a | none
    return .claim fun e => ¬p e
  | [w "complement", w "of", a] =>
    let .region s ← readPart a | none
    return .region fun e x => ¬s e x
  | [a, w "is", w "in", b] =>
    let .real x ← readPart a | none
    let .region s ← readPart b | none
    return .claim fun e => s e (x e)
  | [a, w "is", w "below", b] => binary "below" (← readPart a) (← readPart b)
  | [a, w "is", w "at", w "most", b] => binary "le" (← readPart a) (← readPart b)
  | [a, w "is", w "continuous", w "at", b] =>
    let .fn f ← readPart a | none
    let .real x ← readPart b | none
    return .claim fun e => continuousAt (f e) (x e)
  | [a, w "tends", w "to", b, w "at", c] =>
    let .fn f ← readPart a | none
    let .real l ← readPart b | none
    let .real x ← readPart c | none
    return .claim fun e => limitAt (f e) (x e) (l e)
  | [a, w "converges", w "to", b] =>
    let .seq u ← readPart a | none
    let .real l ← readPart b | none
    return .claim fun e => converges (u e) (l e)
  | [a, w op, b, w "on", c] =>
    let .real x ← readPart a | none
    let .fn f ← readPart b | none
    let .region s ← readPart c | none
    match op with
    | "minimizes" => return .claim fun e => minimumOn (x e) (f e) (s e)
    | "maximizes" => return .claim fun e => maximumOn (x e) (f e) (s e)
    | _ => none
  | [w "probability", w "of", a, w "under", b] =>
    let .region s ← readPart a | none
    let .law p ← readPart b | none
    return .real fun e => probability (p e) (s e)
  | [w "expectation", w "of", a, w "under", b] =>
    let .fn f ← readPart a | none
    let .law p ← readPart b | none
    return .real fun e => expectation (p e) (f e)
  | [a, w op, b] =>
    guard (op != "below" && op != "le")
    binary op (← readPart a) (← readPart b)
  | _ => none

def elaborate : Nat → Context → Phrase → Option Term
  | 0, _, _ => none
  | n+1, Γ, p =>
    match parts p with
    | [w "For", w "every", w k, w x, g b] =>
      bindAs false k x Γ (fun Δ => elaborate n Δ b)
    | [w "There", w "exists", w k, w x, g b] =>
      bindAs true k x Γ (fun Δ => elaborate n Δ b)
    | ps => clause (fun
      | w x => lookup Γ x
      | g b => elaborate n Γ b) ps

def meaning (p : Phrase) : Option Prop := do
  let .claim f ← elaborate p.chars.length [] p | none
  return f {}

def check (s : String) : Option Prop := do
  let p ← parse s
  guard (p.ok && render p == s)
  meaning p

def denotes (s : String) (P : Prop) :=
  ∃ p : Phrase, p.clean ∧ render p = s ∧ meaning p = some P

theorem verified {s : String} {P : Prop} (h : denotes s P) : check s = some P := by
  obtain ⟨p,hp,rfl,hm⟩ := h
  simp [check, roundTrip p hp, (clean_iff p).mpr hp, hm]

theorem check_iff (s : String) (P : Prop) : check s = some P ↔ denotes s P := by
  refine ⟨?_, verified⟩
  unfold check
  cases h : parse s with
  | none => simp
  | some p =>
    by_cases good : (p.ok && render p == s) = true
    · obtain ⟨ok, same⟩ := Bool.and_eq_true_iff.mp good
      intro he
      exact ⟨p, (clean_iff p).mp ok, eq_of_beq same, by simpa [guard,ok,eq_of_beq same] using he⟩
    · simp at good
      have hn : ¬(p.ok = true ∧ render p = s) := fun h => good h.1 h.2
      simp [guard,hn]

theorem uniqueMeaning {s : String} {P Q : Prop} (a : denotes s P) (b : denotes s Q) : P = Q :=
  Option.some.inj ((verified a).symm.trans (verified b))

end
end RosettaMath
