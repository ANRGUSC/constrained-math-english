
open CME

def processBook (args : List String) : IO Unit := do
  let [dictionary,book] := args | throw (IO.userError "dictionary and book required")
  let mut d : Dictionary := []
  for entry in (← IO.FS.readFile dictionary).splitOn "\n" do
    if entry.isEmpty then continue
    let [k,v] := entry.splitOn "\t" | throw (IO.userError entry)
    if (d.lookup k).isSome then throw (IO.userError k)
    d := (k,v)::d
  for segment in (← IO.FS.readFile book).splitOn "\n\n" do
    let name :: rows := segment.trimAsciiEnd.toString.splitOn "\n" | throw (IO.userError segment)
    let s := String.intercalate "\n" rows
    if let some target := compile d s then
      IO.println (name ++ "\t" ++ target)
    else
      let mut stack : Stack := []
      for row in rows.reverse do
        let some ys := step d row stack | throw (IO.userError (name ++ ": " ++ row))
        stack := ys
      throw (IO.userError name)

def main (args : List String) : IO Unit := do
  match args with
  | [a,b,c,d] => processBook [a,b] *> processBook [c,d]
  | [a,b] => processBook [a,b]
  | _ => throw (IO.userError "Supply one or two lexicon and book pairs")
