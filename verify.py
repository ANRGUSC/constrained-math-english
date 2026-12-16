"""Build a Lean certificate for an exact statement. No Lean input accepted from the text."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

HEADER = """import RosettaMath
open RosettaMath
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
"""

def certificate(s, compact=False):
    if not re.fullmatch(r"[a-zA-Z0-9 ()]+", s):
        raise ValueError("Expected one canonical ASCII phrase without a newline")
    source = ("normalize " if compact else "") + json.dumps(s)
    return HEADER + f"""
def sourceText : String := {source}
def target : Prop := (check sourceText).get (by rfl)
theorem reading : denotes sourceText target :=
  (check_iff _ _).mp (by rfl)
#print axioms reading
"""

def run(program):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"Reading.lean"
        path.write_text(program, encoding="utf-8")
        subprocess.run(["lake","env","lean",str(path)], check=True,
                       cwd=Path(__file__).resolve().parent)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("statement")
    ap.add_argument("--save",type=Path)
    ap.add_argument("--compact",action="store_true",help="omit outer parentheses")
    args = ap.parse_args()
    program = certificate(args.statement,args.compact)
    run(program)
    if args.save:
        with args.save.open("x",encoding="utf-8") as f:
            f.write(program)
    print("Checked statement meaning. Truth and manuscript intent remain separate.")
