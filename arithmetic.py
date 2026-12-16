"""Verify exact arithmetic text with just Lean and Python."""
import argparse
import subprocess
import document
from language import from_english

def program(text):
    c = from_english(text)
    if c.english() != text:
        raise ValueError("Expected canonical text. Review this proposal first:\n" + c.english())
    result = document.theorem(c, "claim")
    if result is None:
        raise ValueError("Unsupported names")
    decl, proposition, proof = result
    return document.THEORY + f"""
open RosettaContract
set_option maxRecDepth 4096
def claim : Spec := {c.spec()}
{decl}
theorem reading : {proposition} := {proof}
theorem target : close claim = ({c.lean()}) := rfl
#print axioms reading
#print axioms target
#print axioms Controlled.unambiguous
"""

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("statement")
    args = cli.parse_args()
    subprocess.run(["lean", "--stdin"], input=program(args.statement), text=True, check=True)
