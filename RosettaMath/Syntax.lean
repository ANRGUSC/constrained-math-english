namespace RosettaMath

/-- A phrase is a sequence of words and subphrases, ending in a closing bracket. -/
inductive Phrase where
  | stop
  | word (s : String) (rest : Phrase)
  | group (inner rest : Phrase)
  deriving Repr, DecidableEq

def letter (c : Char) := c != ' ' && c != '(' && c != ')' && !c.isWhitespace

def Phrase.clean : Phrase → Prop
  | .stop => True
  | .word s r => s.toList ≠ [] ∧ (∀ c ∈ s.toList, letter c = true) ∧ r.clean
  | .group i r => i.clean ∧ r.clean

def Phrase.ok : Phrase → Bool
  | .stop => true
  | .word s r => (!s.toList.isEmpty && s.toList.all letter) && r.ok
  | .group i r => i.ok && r.ok

theorem clean_iff (p : Phrase) : p.ok = true ↔ p.clean := by
  induction p <;> simp_all [Phrase.ok, Phrase.clean, and_assoc]

def Phrase.chars : Phrase → List Char
  | .stop => [')']
  | .word s r => s.toList ++ ' ' :: r.chars
  | .group i r => '(' :: ' ' :: i.chars ++ ' ' :: r.chars

def render (p : Phrase) := String.ofList ('(' :: ' ' :: p.chars)

def scan : Nat → List Char → Option (Phrase × List Char)
  | 0, _ => none
  | n+1, xs =>
    if xs.head? == some ')' then some (.stop, xs.drop 1)
    else if xs.head? == some '(' then do
      guard (xs[1]? == some ' ')
      let (i, ' ' :: ys) ← scan n (xs.drop 2) | none
      let (r, zs) ← scan n ys
      return (.group i r, zs)
    else do
      let ' ' :: ys := xs.dropWhile letter | none
      let w := xs.takeWhile letter
      guard (!w.isEmpty)
      let (r, zs) ← scan n ys
      return (.word (String.ofList w) r, zs)

def parse (s : String) : Option Phrase := do
  let '(' :: ' ' :: xs := s.toList | none
  let (p, []) ← scan xs.length xs | none
  return p

theorem scan_chars (p : Phrase) (h : p.clean) (suffix : List Char) (n : Nat)
    (fuel : p.chars.length ≤ n) : scan n (p.chars ++ suffix) = some (p, suffix) := by
  induction p generalizing n suffix with
  | stop =>
    cases n with
    | zero => simp [Phrase.chars] at fuel
    | succ n => rfl
  | group i r ih rh =>
    obtain ⟨hi,hr⟩ := h
    simp [Phrase.chars] at fuel
    cases n with
    | zero => omega
    | succ n =>
      simp [Phrase.chars, scan, ih hi (' ' :: (r.chars ++ suffix)) n (by omega),
        rh hr suffix n (by omega), bind, Option.bind, guard, pure, Pure.pure]
  | word s r rh =>
    obtain ⟨hne,ok,hr⟩ := h
    simp [Phrase.chars] at fuel
    cases n with
    | zero => omega
    | succ n =>
      have no (c : Char) (hc : letter c = false) :
          ((s.toList ++ ' ' :: (r.chars ++ suffix)).head? == some c) = false := by
        cases e : s.toList with
        | nil => contradiction
        | cons a as =>
          have ha := ok a (by simp [e])
          have : a ≠ c := by intro he; subst a; simp [hc] at ha
          simp [this]
      rw [Phrase.chars, List.append_assoc, List.cons_append, scan, no ')' rfl, no '(' rfl,
        List.dropWhile_append_of_pos ok, List.takeWhile_append_of_pos ok]
      simp [letter, hne, rh hr suffix n (by omega), bind, Option.bind, guard, pure, Pure.pure]

theorem roundTrip (p : Phrase) (h : p.clean) : parse (render p) = some p := by
  have hs := scan_chars p h [] p.chars.length (by exact Nat.le_refl _)
  simp only [List.append_nil] at hs
  simp [parse, render, hs]

theorem unambiguous {p q : Phrase} (hp : p.clean) (hq : q.clean)
    (e : render p = render q) : p = q :=
  Option.some.inj ((roundTrip p hp).symm.trans ((congrArg parse e).trans (roundTrip q hq)))

end RosettaMath
