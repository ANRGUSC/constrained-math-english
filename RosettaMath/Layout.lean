import RosettaMath.Meaning

namespace RosettaMath

/-- Layout omits the outside pair and treats parentheses as separate words.
Only whitespace and grouping punctuation are processed. -/
def normalize (s : String) : String := Id.run do
  let mut out : List Char := ['(']
  let mut inWord := false
  for c in s.toList do
    if c.isWhitespace then
      inWord := false
    else if c == '(' || c == ')' then
      out := c :: ' ' :: out
      inWord := false
    else
      if !inWord then out := ' ' :: out
      out := c :: out
      inWord := true
  return String.ofList (')' :: ' ' :: out).reverse

def reads (s : String) (P : Prop) := denotes (normalize s) P

theorem uniqueReading {s : String} {P Q : Prop} (a : reads s P) (b : reads s Q) : P = Q :=
  uniqueMeaning a b

theorem layoutTree {s : String} {a b : Phrase} (ha : a.clean) (hb : b.clean)
    (h : render a = normalize s) (k : render b = normalize s) : a = b :=
  unambiguous ha hb (h.trans k.symm)

end RosettaMath
