/- Included verbatim after imports in the generated, replayable certificates. -/
namespace RosettaContract
set_option autoImplicit false

inductive Spec where
  | allN : (Nat → Spec) → Spec
  | someN : (Nat → Spec) → Spec
  | allZ : (Int → Spec) → Spec
  | someZ : (Int → Spec) → Spec
  | row : List Prop → Prop → Spec

def accepts (ps : List Prop) : Prop := ps.foldr And True
def applyAll (ps : List Prop) (p : Prop) : Prop := ps.foldr (fun h r => h → r) p

theorem curryRow (ps : List Prop) (p : Prop) :
    applyAll ps p ↔ (accepts ps → p) := by
  induction ps with
  | nil => exact ⟨fun hp _ => hp, fun h => h trivial⟩
  | cons a as ih =>
    change (a → applyAll as p) ↔ (a ∧ accepts as → p)
    exact ⟨fun f h => (ih.mp (f h.1)) h.2, fun f x => ih.mpr (fun y => f ⟨x, y⟩)⟩

def close : Spec → Prop
  | .allN f => ∀ n, close (f n)
  | .someN f => ∃ n, close (f n)
  | .allZ f => ∀ z, close (f z)
  | .someZ f => ∃ z, close (f z)
  | .row ps p => applyAll ps p

/-- Even existential choices are compared at *every* assignment, before closing. -/
def aligned : Spec → Spec → Prop
  | .allN f, .allN g => ∀ n, aligned (f n) (g n)
  | .someN f, .someN g => ∀ n, aligned (f n) (g n)
  | .allZ f, .allZ g => ∀ z, aligned (f z) (g z)
  | .someZ f, .someZ g => ∀ z, aligned (f z) (g z)
  | .row ps p, .row qs q => (accepts ps ↔ accepts qs) ∧ (p ↔ q)
  | _, _ => False

theorem sound {s t : Spec} (h : aligned s t) : close s ↔ close t := by
  induction s generalizing t with
  | allN f ih | allZ f ih =>
    cases t <;> try exact False.elim h
    exact forall_congr' (fun n => ih n (h n))
  | someN f ih | someZ f ih =>
    cases t <;> try exact False.elim h
    exact exists_congr (fun n => ih n (h n))
  | row ps p =>
    cases t <;> try exact False.elim h
    exact (curryRow ps p).trans ((imp_congr h.1 h.2).trans (curryRow _ _).symm)

/-- Supplemental evidence only. Agreement for admissible assignments can coexist
    with a concrete separation in the stronger unguarded comparison. -/
def onDomain : Spec → Spec → Prop
  | .allN f, .allN g => ∀ n, onDomain (f n) (g n)
  | .someN f, .someN g => ∀ n, onDomain (f n) (g n)
  | .allZ f, .allZ g => ∀ z, onDomain (f z) (g z)
  | .someZ f, .someZ g => ∀ z, onDomain (f z) (g z)
  | .row ps p, .row qs q => (accepts ps ↔ accepts qs) ∧ (accepts ps → (p ↔ q))
  | _, _ => False

theorem onDomainSound {s t : Spec} (h : onDomain s t) : close s ↔ close t := by
  induction s generalizing t with
  | allN f ih | allZ f ih =>
    cases t <;> try exact False.elim h
    exact forall_congr' (fun n => ih n (h n))
  | someN f ih | someZ f ih =>
    cases t <;> try exact False.elim h
    exact exists_congr (fun n => ih n (h n))
  | row ps p =>
    cases t <;> try exact False.elim h
    apply (curryRow ps p).trans
    refine Iff.trans ?_ (curryRow _ _).symm
    exact ⟨fun f y => (h.2 (h.1.mpr y)).mp (f (h.1.mpr y)),
           fun f x => (h.2 x).mpr (f (h.1.mp x))⟩

/-- Represent an initial natural universal telescope over Int. Any negative
    coordinate disables the joint guard. This retains truncated Nat arithmetic. -/
def liftNat (s : Spec) (p : Prop) : Spec :=
  match s with
  | .allN f => .allZ fun z => liftNat (f z.toNat) (p ∧ 0 ≤ z)
  | .row ps q => .row (p :: ps) q
  | s => .row [] (p → close s)

theorem liftNatSound (s : Spec) (p : Prop) : close (liftNat s p) ↔ (p → close s) := by
  induction s generalizing p with
  | allN f ih =>
    change (∀ z : Int, close (liftNat (f z.toNat) (p ∧ 0 ≤ z))) ↔ (p → ∀ n, close (f n))
    constructor
    · intro h hp n
      have hx := (ih (n : Int).toNat _).mp (h n) ⟨hp, Int.natCast_nonneg n⟩
      simpa using hx
    · intro h z
      exact (ih _ _).mpr (fun h' => h h'.1 _)
  | row ps q =>
    change (p → applyAll ps q) ↔ (p → applyAll ps q)
    rfl
  | _ => rfl

theorem liftBridge {s t : Spec} (h : onDomain (liftNat s True) t) : close s ↔ close t := by
  have he : close (liftNat s True) ↔ close s := (liftNatSound _ _).trans (iff_of_eq (true_implies _))
  exact he.symm.trans (onDomainSound h)

theorem squareOrder (x y : Int) : (x^2 ≤ y^2) ↔ x.natAbs ≤ y.natAbs := by
  have sq (a : Int) : a ^ 2 = ((a.natAbs ^ 2 : Nat) : Int) := by
    rw [Int.pow_succ, Nat.pow_succ, Int.pow_one, Nat.pow_one, Int.natAbs_mul_self]
  rw [sq x, sq y, Int.ofNat_le, Nat.pow_le_pow_iff_left (by decide : 2 ≠ 0)]

theorem nonzeroProduct (x y : Nat) : x * y ≠ 0 ↔ x ≠ 0 ∧ y ≠ 0 := by
  simp only [ne_eq, Nat.mul_eq_zero]; omega

theorem moveWitness {α : Type} [Nonempty α] {p : Prop} {q : α → Prop} :
    (p → ∃ x, q x) ↔ ∃ x, p → q x := by
  constructor
  · intro f
    by_cases h : p
    · obtain ⟨x, hx⟩ := f h
      exact ⟨x, fun _ => hx⟩
    · exact ⟨Classical.choice (inferInstance : Nonempty α), fun hp => False.elim (h hp)⟩
  · rintro ⟨x, hx⟩ h
    exact ⟨x, hx h⟩

theorem moveUniversal {α : Type} {p : Prop} {q : α → Prop} :
    (p → ∀ x, q x) ↔ ∀ x, p → q x := ⟨fun f x h => f h x, fun f h x => f x h⟩

theorem prodBefore (x : Nat) : x * (x-1) = x^2-x := by
  rw [Nat.mul_sub, Nat.mul_one, Nat.pow_succ, Nat.pow_one]

theorem twicePairs (n : Nat) : 2 * (n * (n - 1) / 2) = n * (n - 1) := by
  apply Nat.mul_div_cancel'
  apply Nat.dvd_of_mod_eq_zero
  rw [Nat.mul_mod]
  rcases Nat.mod_two_eq_zero_or_one n with h|h <;> rw [h] <;> omega

/- Arithmetic rewrites are unconditional, even on assignments excluded by a guard. -/
theorem productSign (x y : Int) : 0 ≤ x*y ↔
    (x ≥ 0 ∧ y ≥ 0) ∨ (x ≤ 0 ∧ y ≤ 0) := by
  constructor
  · intro h
    by_cases a : x < 0
    · by_cases b : y > 0
      · have := Int.mul_neg_of_neg_of_pos a b
        omega
      · omega
    · by_cases b : y < 0
      · by_cases c : x > 0
        · have := Int.mul_neg_of_pos_of_neg c b
          omega
        · omega
      · omega
  · rintro (⟨h,k⟩|⟨h,k⟩)
    · exact Int.mul_nonneg h k
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h k

theorem productBound (b k n x : Nat) : b ≥ k * (n - x) ↔ b + k*x ≥ n*k := by
  change (k * (n-x) ≤ b) ↔ _
  rw [Nat.mul_sub, Nat.sub_le_iff_le_add, Nat.mul_comm k n]

theorem sqSub (x y : Nat) : y ≤ x^2 - x ↔ y + x ≤ x*x := by
  rw [Nat.pow_two]
  apply Nat.le_sub_iff_add_le
  cases x with
  | zero => decide
  | succ n => exact Nat.le_mul_of_pos_left _ (Nat.succ_pos n)

theorem squareResidue (x : Nat) : x^2 % 4 = 0 ↔ x*x % 4 ≠ 1 := by
  rw [Nat.pow_two, Nat.mul_mod]
  have lt := Nat.mod_lt x (by decide : 0 < 4)
  have : x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by omega
  rcases this with h|h|h|h <;> rw [h] <;> decide

theorem upperDiv (n k h : Nat) : n / k ≤ h ↔ k = 0 ∨ n < (h+1)*k := by
  by_cases a : k = 0
  · simp [a]
  · rw [Nat.div_le_iff_le_mul (by omega : 0 < k), Nat.add_mul, Nat.one_mul]
    omega

theorem neighbors (x : Nat) : (x+1)*(x-1) = x*x-1 := by
  cases x with
  | zero => decide
  | succ n =>
    rw [Nat.succ_sub_one]
    have e : (n+1)*(n+1) = (n+1+1)*n + 1 := by grind
    omega

theorem powerDifference (x k : Nat) : (x^k+1)*(x^k-1) = x^(k+k)-1 := by
  rw [neighbors, Nat.pow_add]

theorem remRange (n k : Nat) : n % k < k ∨ k = 0 := by
  by_cases h : k = 0
  · exact .inr h
  · exact .inl (Nat.mod_lt n (by omega))

theorem squareZero (x : Int) : x^2 = 0 ↔ x = 0 := by
  rw [Int.pow_succ, Int.pow_one, Int.mul_eq_zero]
  exact ⟨fun h => h.elim id id, Or.inl⟩

theorem squaresPositive (x y : Int) : x^2 + y^2 ≥ 1 ↔ ¬ (x = 0 ∧ y = 0) := by
  have := Int.sq_nonneg x
  have := Int.sq_nonneg y
  have := squareZero x
  have := squareZero y
  omega

theorem cubeStrict (x y : Int) (h : x < y) : x^3 < y^3 := by
  have t : 0 < (x+y)^2 + x^2 + y^2 := by
    have := Int.sq_nonneg (x+y)
    have := (squaresPositive x y).mpr (by omega)
    omega
  have e : (y-x)*((x+y)^2 + x^2 + y^2) = 2*(y^3-x^3) := by grind
  have p := Int.mul_pos (show 0 < y-x by omega) t
  omega

theorem cubeOrder (x y : Int) : x^3 ≤ y^3 ↔ x ≤ y := by
  by_cases h : x = y
  · simp [h]
  · by_cases h' : x < y
    · have := cubeStrict x y h'
      omega
    · have := cubeStrict y x (by omega)
      omega

/- Rewrites for denominators, monotone embeddings and modular arithmetic. -/
theorem lowerDiv (x y z : Nat) : x ≤ y / z ↔ (z = 0 ∧ x = 0) ∨ (0 < z ∧ x*z ≤ y) := by
  by_cases h : z = 0
  · simp [h]
  · rw [Nat.le_div_iff_mul_le (by omega : 0 < z)]
    omega

theorem natPowEq (a b n : Nat) : a^n = b^n ↔ n = 0 ∨ a = b := by
  by_cases hn : n = 0
  · simp [hn]
  · rw [Nat.pow_left_inj hn]
    omega

theorem natPowLe (a b n : Nat) : a^n ≤ b^n ↔ n = 0 ∨ a ≤ b := by
  by_cases hn : n = 0
  · simp [hn]
  · rw [Nat.pow_le_pow_iff_left hn]
    omega

theorem intSqEq (a b : Int) : a^2 = b^2 ↔ a.natAbs = b.natAbs := by
  have := squareOrder a b
  have := squareOrder b a
  omega

theorem scaleSquare (a b x : Int) : a*x^2 ≤ b*x^2 ↔ x = 0 ∨ a ≤ b := by
  by_cases e : x = 0
  · simp [e]
  · have h : 0 < x^2 := by
      have := squareZero x
      have := Int.sq_nonneg x
      omega
    exact ⟨fun hle => .inr (Int.le_of_mul_le_mul_right hle h),
           fun hle => Int.mul_le_mul_of_nonneg_right (hle.resolve_left e) (Int.sq_nonneg _)⟩

theorem halfProduct (a b n : Nat) : 4*a*b ≤ n^2 ↔ a*b ≤ (n/2)*((n+1)/2) := by
  have h : n^2 = 4*((n/2)*((n+1)/2)) + n%2 := by
    let k := n/2
    have : n = 2*k ∨ n = 2*k+1 := by unfold k; omega
    rcases this with h|h <;> rw [h]
    · rw [show 2*k/2=k by omega, show (2*k+1)/2=k by omega, show 2*k%2=0 by omega]
      grind
    · rw [show (2*k+1)/2=k by omega, show (2*k+1+1)/2=k+1 by omega, show (2*k+1)%2=1 by omega]
      grind
  rw [Nat.mul_assoc, h]
  omega

theorem quotientInterval (n d q : Nat) :
    q*d ≤ n ∧ n < (q+1)*d ↔ 0 < d ∧ q = n/d := by
  by_cases h : d = 0
  · simp [h]
  · rw [Nat.add_mul, Nat.one_mul, eq_comm (a := q), Nat.div_eq_iff (by omega : 0 < d)]
    omega

theorem beforePos (n : Nat) : 0 < n * (n-1) ↔ 2 ≤ n := by
  have := nonzeroProduct n (n-1)
  omega

theorem integerModScale (a b d : Int) : 0 < a → ((a*b) % (a*d) = 0 ↔ b % d = 0) := by
  intro h
  rw [Int.mul_emod_mul_of_pos _ _ h, Int.mul_eq_zero]
  omega

theorem offsetDivRem (x y z q : Nat) (h : 0 < z) :
    (x ≥ y ∧ (x-y)/z = q ∧ (x-y)%z = 0) ↔ z*q + y = x := by
  constructor
  · rintro ⟨a,b,c⟩
    have t := Nat.mod_add_div (x-y) z
    rw [b, c] at t
    omega
  · intro hx
    rw [← hx, Nat.add_sub_cancel, Nat.mul_div_cancel_left _ h, Nat.mul_mod_right]
    omega

theorem shiftModOne (n k : Nat) (hk : 1 < k) :
    (n+k-1)%k = 0 ↔ n%k = 1 := by
  cases n with
  | zero =>
    rw [Nat.zero_add, Nat.mod_eq_of_lt (by omega : k-1 < k), Nat.zero_mod]
    omega
  | succ m =>
    rw [show m.succ+k-1 = m+k by omega, Nat.add_mod_right]
    rw [Nat.mod_eq_iff, Nat.mod_eq_iff]
    constructor
    · rintro (h|⟨_, t, e⟩)
      · omega
      · exact .inr ⟨hk, t, by omega⟩
    · rintro (h|⟨_, t, e⟩)
      · omega
      · exact .inr ⟨by omega, t, by omega⟩

theorem quotientOffset (x y z q : Nat) :
    (x ≥ y ∧ (x-y)/z = q ∧ (x-y)%z = 0) ↔
    if z = 0 then x = y ∧ q = 0 else z*q + y = x := by
  by_cases h : z = 0
  · simp [h]; omega
  · rw [ite_eq_right h, offsetDivRem x y z q (by omega)]

theorem quotientFloor (n k q : Nat) :
    q*k*(k-1) ≤ n*(n-1) ∧ n*(n-1) < (q+1)*k*(k-1) ↔
    k ≥ 2 ∧ q = (n^2-n)/(k^2-k) := by
  rw [Nat.mul_assoc, Nat.mul_assoc, quotientInterval, beforePos, prodBefore, prodBefore]

theorem rebalance (a b : Nat) (h : b ≤ a) : (a+b)^2 = (a-b)^2 + 4*a*b := by
  have hx := Nat.sub_add_cancel h
  generalize a-b = d at *
  rw [← hx]; grind

theorem balancedSquare (a b z : Nat) :
    (a ≥ b ∧ b ≥ 1) ∧ (a+b)^2 = (a-b)^2 + 4*z^2 ↔
    (0 < b ∧ b ≤ a) ∧ a*b = z^2 := by
  by_cases h : b ≤ a
  · rw [rebalance _ _ h, Nat.mul_assoc]
    omega
  · omega

theorem squareSumOrder (a b : Nat) : (a+2*b)^2 ≥ 16*b^2 ↔ a ≥ 2*b := by
  have : 16*b^2 = (4*b)^2 := by grind
  rw [this]
  change (4*b)^2 ≤ (a+2*b)^2 ↔ _
  rw [natPowLe]
  omega

theorem positiveMultiple (a b : Nat) (ha : 0 < a) (hb : 0 < b) (h : a%b = 0) :
    0 < a/b := by
  apply Nat.div_pos_iff.mpr
  refine ⟨hb, ?_⟩
  by_cases lt : a < b
  · rw [Nat.mod_eq_of_lt lt] at h
    omega
  · omega

theorem divisionPositive (n k : Nat) : n/k ≥ 1 ↔ 0 < k ∧ k ≤ n :=
  Nat.div_pos_iff

theorem congruenceOne (n k : Nat) :
    k > 1 ∧ (n+k-1)%k = 0 ↔ k > 1 ∧ n%k = 1 :=
  ⟨fun h => ⟨h.1, (shiftModOne _ _ h.1).mp h.2⟩,
   fun h => ⟨h.1, (shiftModOne _ _ h.1).mpr h.2⟩⟩

theorem startFactor (x : Nat) : (x-1)*(x+1) = x^2-1 := by
  rw [Nat.mul_comm, neighbors, Nat.pow_two]

theorem doubleFactor (x k : Nat) : (x^k-1)*(x^k+1) = x^(k+k)-1 := by
  rw [Nat.mul_comm, powerDifference]

theorem positivePower (x k z : Nat) (h : k ≠ 0) :
    x^k = z+1 ↔ x > 0 ∧ x^k-1 = z := by
  by_cases a : x = 0
  · rw [a, Nat.zero_pow (by omega : 0 < k)]
    omega
  · have := Nat.pow_pos (n:=k) (show 0 < x by omega)
    omega

theorem scaledCongruence {a b m t : Int} (ht : 0 < t) (h : b = t*a) :
    a%m = 0 ↔ b%(t*m) = 0 := by
  rw [h, integerModScale _ _ _ ht]

-- A provable statement can lose admissible inputs while preserving truth.
example : ¬ aligned (.allN (fun x => .row [] (x = x)))
    (.allN (fun x => .row [0 < x] (x = x))) :=
  fun h => Nat.lt_irrefl 0 (((h 0).1.mp trivial).1)
#print axioms sound
end RosettaContract
/- Closed source language. An external parser may *propose* syntax. Lean checks its
   canonical text and independently computes its denotation, including bound slots. -/
namespace RosettaContract.Controlled
set_option autoImplicit false

inductive AOp where | plus | minus | times | div | rem
inductive Cmp where | eq | ne | le | lt | ge | gt
inductive Conn where | conj | disj | impl | iff
inductive NumTerm where
  | index (i : Nat)
  | lit (n : Nat)
  | neg (a : NumTerm)
  | power (a : NumTerm) (k : Nat)
  | bin (op : AOp) (a b : NumTerm)
inductive Formula where
  | truth (b : Bool)
  | cmp (op : Cmp) (a b : NumTerm)
  | neg (a : Formula)
  | binary (op : Conn) (a b : Formula)
structure Document where
  signed : Bool
  binders : List (Bool × String) -- true for existential
  inputs : List Formula
  output : Formula

def binaryText (a op b : String) := "(" ++ a ++ " " ++ op ++ " " ++ b ++ ")"

def NumTerm.text (xs : List String) : NumTerm → String
  | .index i => xs.getD i "?"
  | .lit n => toString n
  | .neg a => "(negative " ++ a.text xs ++ ")"
  | .power a k => binaryText (a.text xs) "to the power" (toString k)
  | .bin op a b =>
    binaryText (a.text xs) (match op with
      | .plus => "plus" | .minus => "minus" | .times => "times"
      | .div => "divided by" | .rem => "modulo") (b.text xs)

def Formula.text (xs : List String) : Formula → String
  | .truth b => if b then "True" else "False"
  | .neg a => "(not " ++ a.text xs ++ ")"
  | .cmp op a b => binaryText (a.text xs) (match op with
    | .eq => "equals" | .ne => "differs from" | .le => "is at most"
    | .lt => "is less than" | .ge => "is at least" | .gt => "is greater than") (b.text xs)
  | .binary op a b => binaryText (a.text xs) (match op with
    | .conj => "and" | .disj => "or" | .impl => "implies" | .iff => "if and only if") (b.text xs)

def Document.text (d : Document) : String :=
  let xs := d.binders.map Prod.snd
  let decls := d.binders.map fun (ex, x) =>
    (if ex then (if d.signed then "There exists an " else "There exists a ") else "For every ") ++
    (if d.signed then "integer " else "natural number ") ++ x ++ ".\n"
  String.join decls ++ String.join (d.inputs.map fun p => "Assume " ++ p.text xs ++ ".\n") ++
    "Then " ++ d.output.text xs ++ "."

def NumTerm.valid (z : Bool) (size : Nat) : NumTerm → Bool
  | .index i => i < size
  | .lit _ => true
  | .neg a => z && a.valid z size
  | .power a k => k ≤ 128 && a.valid z size
  | .bin _ a b => a.valid z size && b.valid z size

def Formula.valid (z : Bool) (size : Nat) : Formula → Bool
  | .truth _ => true
  | .neg a => a.valid z size
  | .cmp _ a b => a.valid z size && b.valid z size
  | .binary _ a b => a.valid z size && b.valid z size

def labelOK (x : String) : Bool :=
  match x.toList with
  | a :: rest => a.isAlpha && rest.all Char.isDigit
  | [] => false

def Document.wellFormed (d : Document) : Bool :=
  let xs := d.binders.map Prod.snd
  (!d.signed || !xs.isEmpty) && xs.all labelOK && decide xs.Nodup &&
    (d.inputs ++ [d.output]).all (Formula.valid d.signed xs.length)

def NumTerm.value {α : Type} [NatCast α] [Add α] [Sub α] [Mul α] [Div α] [Mod α] [Pow α Nat]
    (negate : α → α) (xs : List α) : NumTerm → α
  | .index i => xs.getD i (Nat.cast 0)
  | .lit n => Nat.cast n
  | .neg a => negate (a.value negate xs)
  | .power a k => (a.value negate xs)^k
  | .bin op a b =>
    let u := a.value negate xs
    let v := b.value negate xs
    match op with
    | .plus => u + v | .minus => u - v | .times => u * v
    | .div => u / v | .rem => u % v

def Formula.value {α : Type} [LE α] [LT α] (f : NumTerm → α) : Formula → Prop
  | .truth b => if b then True else False
  | .neg a => ¬ a.value f
  | .cmp op a b =>
    match op with
    | .eq => f a = f b | .ne => f a ≠ f b | .le => f a ≤ f b
    | .lt => f a < f b | .ge => f a ≥ f b | .gt => f a > f b
  | .binary op a b =>
    match op with
    | .conj => a.value f ∧ b.value f | .disj => a.value f ∨ b.value f
    | .impl => a.value f → b.value f | .iff => a.value f ↔ b.value f

def nest {α : Type} (allQ exQ : (α → Spec) → Spec) (row : List α → Spec)
    (xs : List α) : List (Bool × String) → Spec
  | [] => row xs
  | (ex,_) :: rest => (if ex then exQ else allQ)
      (fun x => nest allQ exQ row (xs ++ [x]) rest)

def Document.meaning (d : Document) : Spec :=
  if d.signed then
    nest .allZ .someZ (fun xs =>
      let f := Formula.value (NumTerm.value Neg.neg xs)
      .row (d.inputs.map f) (f d.output)) [] d.binders
  else
    nest .allN .someN (fun xs =>
      let f := Formula.value (NumTerm.value id xs)
      .row (d.inputs.map f) (f d.output)) [] d.binders

/- The printer alone is insufficient evidence. Reconstruct the tree from the
   exact characters, independently of the proposed indices and domain. -/
abbrev Item := Sum NumTerm Formula

def reduce : List (Sum String Item) → Option (List (Sum String Item))
  | .inr (.inl a) :: .inl "negative" :: .inl "(" :: xs =>
    some (.inr (.inl (.neg a)) :: xs)
  | .inr (.inr a) :: .inl "not" :: .inl "(" :: xs =>
    some (.inr (.inr (.neg a)) :: xs)
  | .inr b :: .inl op :: .inr a :: .inl "(" :: xs => do
    let t ← match a, b with
      | .inl l, .inl r =>
        let ar := fun o => some (Sum.inl (NumTerm.bin o l r) : Item)
        let cmp := fun o => some (Sum.inr (Formula.cmp o l r) : Item)
        match op with
        | "plus" => ar .plus | "minus" => ar .minus | "times" => ar .times
        | "divided" => ar .div | "modulo" => ar .rem
        | "power" => match r with
          | .lit n => some (.inl (.power l n))
          | _ => none
        | "equals" => cmp .eq | "differs" => cmp .ne
        | "most" => cmp .le | "less" => cmp .lt
        | "least" => cmp .ge | "greater" => cmp .gt
        | _ => none
      | .inr l, .inr r =>
        let o ← match op with
          | "and" => some Conn.conj | "or" => some .disj
          | "implies" => some .impl | "iff" => some .iff
          | _ => none
        pure (.inr (.binary o l r))
      | _, _ => none
    return .inr t :: xs
  | _ => none

def decimal (s : String) : Option Nat :=
  if !s.toList.isEmpty && s.toList.all Char.isDigit then
    some (s.toList.foldl (fun n c => 10*n + (c.toNat - 48)) 0)
  else none

def readFormula (names : List String) (words : List String) : Option Formula := do
  let mut stack : List (Sum String Item) := []
  for w in words do
    match w with
    | ")" => stack ← reduce stack
    | "True" => stack := .inr (.inr (.truth true)) :: stack
    | "False" => stack := .inr (.inr (.truth false)) :: stack
    | "only" =>
      let .inl "and" :: tail := stack | none
      stack := .inl "iff" :: tail
    | "if" | "by" | "to" | "the" | "from" | "is" | "at" | "than" => pure ()
    | _ =>
      if let some n := decimal w then stack := .inr (.inl (.lit n)) :: stack
      else if names.contains w then stack := .inr (.inl (.index (names.idxOf w))) :: stack
      else stack := .inl w :: stack
  let [.inr (.inr p)] := stack | none
  return p

def wordsOf (cs : List Char) : List String := Id.run do
  let mut ws := []
  let mut acc := []
  for c in cs do
    if c == ' ' || c == '(' || c == ')' || c == '.' then
      if !acc.isEmpty then ws := String.ofList acc.reverse :: ws
      acc := []
      if c == '(' then ws := "(" :: ws
      if c == ')' then ws := ")" :: ws
    else acc := c :: acc
  return ws.reverse

def linesOf (s : String) : List (List String) := Id.run do
  let mut ls := []
  let mut acc := []
  for c in s.toList do
    if c == '\n' then
      ls := wordsOf acc.reverse :: ls
      acc := []
    else acc := c :: acc
  return (wordsOf acc.reverse :: ls).reverse

/-- Internal decoder. Exact regeneration below rejects noncanonical spellings. -/
def decode (s : String) : Option Document := do
  let mut bs : List (Bool × String) := []
  let mut signed := false
  let mut inputs := []
  for line in linesOf s do
    match line with
    | ["For","every","natural","number",x] => bs := bs ++ [(false,x)]
    | ["There","exists","a","natural","number",x] => bs := bs ++ [(true,x)]
    | ["For","every","integer",x] =>
      signed := true
      bs := bs ++ [(false,x)]
    | ["There","exists","an","integer",x] =>
      signed := true
      bs := bs ++ [(true,x)]
    | "Assume" :: ws => inputs := inputs ++ [← readFormula (bs.map Prod.snd) ws]
    | "Then" :: ws => return ⟨signed, bs, inputs, ← readFormula (bs.map Prod.snd) ws⟩
    | _ => failure
  failure

def Document.valid (d : Document) : Prop :=
  d.wellFormed = true ∧ decode d.text = some d

theorem text_injective {a b : Document} (ha : a.valid) (hb : b.valid)
    (h : a.text = b.text) : a = b :=
  Option.some.inj (ha.2.symm.trans ((congrArg decode h).trans hb.2))

def denotes (s : String) (p : Spec) : Prop :=
  ∃ d : Document, d.valid ∧ d.text = s ∧ d.meaning = p

theorem unambiguous {s : String} {p q : Spec} (h : denotes s p) (k : denotes s q) : p = q := by
  obtain ⟨d, hd, ed, rfl⟩ := h
  obtain ⟨e, he, ee, rfl⟩ := k
  exact congrArg Document.meaning (text_injective hd he (ed.trans ee.symm))

end RosettaContract.Controlled
