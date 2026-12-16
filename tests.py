from verify import certificate, run, HEADER
from study import items, layout
import json

# Targets are hand authored in the fixture, never substituted from user input.
tests = [HEADER, "#print axioms roundTrip", "#print axioms uniqueMeaning"]
for _, text, lean, *_ in items:
    tests.append(f'example : normalize {json.dumps(layout(text))} = {json.dumps(text)} := rfl')
    tests.append(f'example : denotes {json.dumps(text)} ({lean}) := (check_iff _ _).mp (by rfl)')
for text in [
    "( x equals x )", "( For every set S ( S is below 1 ) )",
    "( For every real x ( For every set x ( x equals x ) ) )",
    "( For every function f ( For every set S ( ( f at S ) equals 1 ) ) )",
    "( 1 equals 1 ) ( 0 equals 0 )", "( 1 equals 1", "( 1 equals  1 )",
    "( 1 plus 2 )", "( 1 equals 1 and 2 equals 2 )",
    "( For every law P ( ( probability of P under P ) equals 0 ) )",
    "( There exists group x ( x equals x ) )",
]:
    tests.append(f'example : check {json.dumps(text)} = none := rfl')
run("\n".join(tests))
run(certificate(items[2][1]))
run(certificate(layout(items[0][1]), compact=True))
