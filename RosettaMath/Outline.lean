import Std

namespace RosettaMath.Outline

inductive Unary where
  | every | existsOne | eventually | localDef
  deriving DecidableEq, Repr

inductive Binary where
  | both | either | implies | iff
  deriving DecidableEq, Repr

/-- One token per line after lexical analysis. Payload strings are opaque. -/
inductive Line where
  | leaf (text : String)
  | bind (op : Unary) (payload : String)
  | connect (op : Binary)
  deriving DecidableEq, Repr

inductive Tree where
  | leaf (text : String)
  | bind (op : Unary) (payload : String) (body : Tree)
  | connect (op : Binary) (left right : Tree)
  deriving DecidableEq, Repr

def encode : Tree → List Line
  | .leaf s => [.leaf s]
  | .bind op s b => .bind op s :: encode b
  | .connect op a b => .connect op :: (encode a ++ encode b)

def step : Line → Option (List Tree) → Option (List Tree)
  | .leaf s, some ts => some (.leaf s :: ts)
  | .bind op s, some (b :: ts) => some (.bind op s b :: ts)
  | .connect op, some (a :: b :: ts) => some (.connect op a b :: ts)
  | _, _ => none

def decode (xs : List Line) : Option Tree :=
  match xs.foldr step (some []) with
  | some [t] => some t
  | _ => none

theorem stack (t : Tree) (ts : List Tree) :
    (encode t).foldr step (some ts) = some (t :: ts) := by
  induction t generalizing ts with
  | leaf => rfl
  | bind _ _ _ ih => simp [encode, ih, step]
  | connect _ _ _ ih jh => simp [encode, List.foldr_append, jh, ih, step]

theorem roundTrip (t : Tree) : decode (encode t) = some t := by
  simp [decode, stack]

theorem unique {a b : Tree} (h : encode a = encode b) : a = b :=
  Option.some.inj (by rw [← roundTrip a, h, roundTrip])

#print axioms unique
end RosettaMath.Outline
