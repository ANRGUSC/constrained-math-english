import Std
/- A document is text, never an executable macro. Fixed dictionaries contain
   the domain vocabulary. This file uses no Lean parser or metaprogramming. -/
namespace CME
abbrev Dictionary := List (String × String)

def variableName (s : String) : Bool :=
  match s.toList with
  | c :: cs => c.isAlpha && cs.all Char.isDigit
  | _ => false

def flushWord (s : String) (xs : List String) :=
  if s.isEmpty then xs else s :: xs

def tokens (s : String) : List String :=
  let (w,xs) := s.toList.foldl (fun (w,xs) c =>
    if c.isAlphanum then (w.push c, xs)
    else ("",flushWord (if c == ' ' then "" else String.singleton c) (flushWord w xs)))
    ("", ([] : List String))
  (flushWord w xs).reverse

def operators : Dictionary :=
  [("and","∧"),("or","∨"),("iff","↔"),("implies","→"),("not","¬"),
   ("in","∈"),("≤","≤"),("≥","≥"),("≠","≠"),("×","*"),("−","-"),
   ("+","+"),("-","-"),("*","*"),("/","/"),("^","^"),("=","="),("<","<"),(">",">")]

def atom (d : Dictionary) (w : String) : Option String := do
  if variableName w then return "v" ++ w
  if !w.isEmpty && w.toList.all Char.isDigit then return w
  if let some op := operators.lookup w then return op
  let a ← d.lookup w
  guard (!a.contains "$")
  return a

def applyName (d : Dictionary) (f : String) (args : List String) : Option String := do
  guard (args.all (!·.isEmpty))
  if f == "" then
    guard (args.length == 1)
    return "(" ++ (← args.head?) ++ ")"
  let params := args.map fun a => "(" ++ a ++ ")"
  if variableName f then return "(v" ++ f ++ " " ++ String.intercalate " " params ++ ")"
  let template ← d.lookup f
  if !template.contains "$" then
    return "(" ++ template ++ " " ++ String.intercalate " " params ++ ")"
  let mut out := template
  for i in [:args.length] do
    let mark := "$" ++ toString (i+1)
    guard (out.contains mark)
    out := out.replace mark (← args[i]?)
  guard (!out.contains "$")
  return "(" ++ out ++ ")"

structure Frame where
  name : String
  before : List String
  args : List String

def joinWords (xs : List String) := String.intercalate " " xs.reverse

def scan (d : Dictionary) : List String → List Frame → List String → Option String
  | [], [], ws => do
    guard (!ws.isEmpty)
    return joinWords ws
  | "," :: ts, r :: rs, ws => scan d ts ({r with args := joinWords ws :: r.args} :: rs) []
  | ")" :: ts, r :: rs, ws => do
    let t ← applyName d r.name (joinWords ws :: r.args).reverse
    scan d ts rs (t :: r.before)
  | "(" :: ts, rs, ws => scan d ts (⟨"",ws,[]⟩ :: rs) []
  | f :: "(" :: ts, rs, ws => do
    if (operators.lookup f).isSome ∨ f.toList.all Char.isDigit then
      scan d ts (⟨"", (← atom d f) :: ws, []⟩ :: rs) []
    else scan d ts (⟨f,ws,[]⟩ :: rs) []
  | t :: ts, rs, ws => do scan d ts rs ((← atom d t) :: ws)
  | _,_,_ => none

def expr (d : Dictionary) (s : String) := scan d (tokens s) [] []

/-- A finite set of unambiguous English aliases. Normalize only binder heads,
    never mathematical expressions or quoted vocabulary. -/
def canonicalBinder (raw : String) (ex : Bool) : String := Id.run do
  let s := if ex && raw.startsWith "a " then (raw.drop 2).toString else raw
  let simple := [("natural number ", "natural"), ("real number ", "real"),
    ("rational number ", "rational"), ("complex number ", "complex"),
    ("natural ", "natural"), ("real ", "real"), ("integer ", "integer"),
    ("rational ", "rational"), ("complex ", "complex"),
    ("Boolean ", "boolean"), ("finite index set ", "finite type"),
    ("finite small index set ", "finite small type")]
  for (word,sort) in simple do
    if s.startsWith word then
      let names := (s.drop word.length).toString
      if (names.splitOn " ").all variableName then return names ++ " as " ++ sort
  if s.startsWith "function " then
    if let [name,domainRange] := (s.drop 9).toString.splitOn " from " then
      if let [dom,ran] := domainRange.splitOn " to " then
        if variableName name && !dom.isEmpty && !ran.isEmpty then
          return name ++ " as functions(" ++ dom ++ "," ++ ran ++ ")"
  for (word,constructor) in [("finite subset ", "finiteSubsets"), ("subset ", "subsets")] do
    if s.startsWith word then
      if let [name,dom] := (s.drop word.length).toString.splitOn " of " then
        if variableName name && !dom.isEmpty then
          return name ++ " as " ++ constructor ++ "(" ++ dom ++ ")"
  return raw

def branchLabel (s : String) : Bool :=
  s.startsWith "Also: " && !(s.drop 6).isEmpty &&
    (s.drop 6).toString.toList.all (fun c => (c.toNat < 128 && c.isAlphanum) || c == ' ' || c == '-')

def binder (d : Dictionary) (raw : String) (ex : Bool) : Option String := do
  -- Explicit legacy dictionary phrases retain priority over spelling aliases.
  let s := if (d.lookup ("@" ++ raw)).isSome then raw else canonicalBinder raw ex
  if let some code := d.lookup ("@" ++ s) then
    guard (!ex)
    return "∀ " ++ code ++ ", "
  let [xs,sort] := s.splitOn " as " | do
    let bounds := [(" not in ", " ∉ "), (" distinct from ", " ≠ "), (" in ", " ∈ "), (" from ", " ≥ "), (" above ", " > "),
                   (" below ", " < "), (" through ", " ≤ ")]
    for (word,op) in bounds do
      if let [x,region] := s.splitOn word then
        guard (variableName x)
        return (if ex then "∃ " else "∀ ") ++ "v" ++ x ++ op ++ (← expr d region) ++ ", "
    none
  let names := xs.splitOn " "
  guard (names.all variableName)
  if let some template := d.lookup ("@as " ++ sort) then
    guard (!ex && template.contains "$")
    let mut code := template
    for i in [:names.length] do
      let mark := "$" ++ toString (i + 1)
      guard (code.contains mark)
      code := code.replace mark ("v" ++ (← names[i]?))
    guard (!code.contains "$")
    return "∀ " ++ code ++ ", "
  let ty ← if sort == "inferred" then some "" else do pure (" : " ++ (← expr d sort))
  return String.join (names.map fun x => (if ex then "∃ " else "∀ ") ++ "v" ++ x ++ ty ++ ", ")

inductive Instruction where
  | prefixOp (code : String)
  | assertion (code : String)
  | group
  deriving Repr

def line (d : Dictionary) (s : String) : Option Instruction := do
  if s == "Also" || branchLabel s then return .group
  if s.startsWith "For every " then return .prefixOp (← binder d (s.drop 10).toString false)
  if s.startsWith "There exists " then return .prefixOp (← binder d (s.drop 13).toString true)
  if s.startsWith "Assume " then return .prefixOp ("(" ++ (← expr d (s.drop 7).toString) ++ ") → ")
  if s.startsWith "Let " then
    let x :: parts := ((s.drop 4).toString.splitOn " = ") | none
    guard (variableName x)
    return .prefixOp ("let v" ++ x ++ " := " ++ (← expr d (String.intercalate " = " parts)) ++ "; ")
  if s.startsWith "Show " then return .assertion (← expr d (s.drop 5).toString)
  if s.startsWith "Conclude " then return .assertion (← expr d (s.drop 9).toString)
  none

abbrev Stack := List (Nat × String)
def add (i : Nat) (a : String) (xs : Stack) : Option Stack := do
  match xs with
  | (j,b)::ys =>
    if j == i then return (i,"(" ++ a ++ ") ∧ (" ++ b ++ ")") :: ys
    guard (j < i)
    return (i,a)::xs
  | [] => return [(i,a)]

def step (d : Dictionary) (raw : String) (xs : Stack) : Option Stack := do
  let s := raw.trimAsciiStart.toString
  let n := raw.length - s.length
  guard (n % 2 == 0 && !s.isEmpty)
  let i := n/2
  match ← line d s with
  | .assertion a => add i a xs
  | .group =>
    let (j,a) :: ys := xs | none
    guard (j == i+1)
    add i a ys
  | .prefixOp p =>
    let (j,a) :: ys := xs | none
    guard (j == i)
    return (i,p ++ "(" ++ a ++ ")") :: ys

def execute (run : String → Stack → Option Stack) : List String → Option Stack
  | [] => some []
  | s::ss => (execute run ss).bind (run s)

def compile (d : Dictionary) (source : String) : Option String := do
  let [(0,a)] ← execute (step d) (source.splitOn "\n") | none
  return a

/-- Relational execution. Each source line must be consumed exactly once. -/
inductive Reads (run : String → Stack → Option Stack) : List String → Stack → Prop
  | done : Reads run [] []
  | next {s ss xs ys} : Reads run ss xs → run s xs = some ys → Reads run (s::ss) ys

theorem correct (run : String → Stack → Option Stack) (ss : List String) (xs : Stack) :
    Reads run ss xs ↔ execute run ss = some xs := by
  induction ss generalizing xs with
  | nil =>
    constructor
    · intro h; cases h; rfl
    · intro h; cases Option.some.inj h; exact .done
  | cons a as ih =>
    rw [execute]
    constructor
    · intro h
      cases h with
      | next p q => rw [(ih _).mp p]; exact q
    · cases h : execute run as with
      | none => intro e; contradiction
      | some z => intro e; exact .next ((ih _).mpr h) e

def Reading (d : Dictionary) (s code : String) := Reads (step d) (s.splitOn "\n") [(0,code)]

theorem complete (d : Dictionary) (s a : String) : Reading d s a ↔ compile d s = some a := by
  unfold Reading compile
  rw [correct]
  cases h : execute (step d) (s.splitOn "\n") with
  | none => simp
  | some xs =>
    match xs with
    | [(0,x)] => simp
    | [] => simp
    | [(_+1,_)] => simp
    | _::_::_ => simp

theorem unique {d : Dictionary} {s a b : String} (h : Reading d s a) (k : Reading d s b) : a=b :=
  Option.some.inj (((complete _ _ _).mp h).symm.trans ((complete _ _ _).mp k))
#print axioms unique
end CME
