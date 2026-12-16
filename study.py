"""Matched, synthetic comprehension pilot. No network or participant identifiers."""
import argparse
import json
import random
import statistics
import time
from pathlib import Path

# Ordinary prose, exact controlled text, independent Lean target, probe, answer.
items = [
("Every real number has a strictly larger real number.",
 "( For every real x ( There exists real y ( x is below y ) ) )",
 "∀ x : ℝ, ∃ y : ℝ, x < y", "May the choice of y depend on x?", True),
("There is a single real number larger than every real number.",
 "( There exists real y ( For every real x ( x is below y ) ) )",
 "∃ y : ℝ, ∀ x : ℝ, x < y", "May the choice of y depend on x?", False),
("At any real point of continuity of a real function f, its limit is f evaluated there.",
 "( For every function f ( For every real x ( ( f is continuous at x ) implies ( f tends to ( f at x ) at x ) ) ) )",
 "∀ (f : MapR) (x : ℝ), continuousAt f x → limitAt f x (f x)",
 "Is continuity assumed in this implication?", True),
("A real sequence converging to zero also converges to one.",
 "( For every sequence u ( ( u converges to 0 ) implies ( u converges to 1 ) ) )",
 "∀ u : ℕ → ℝ, converges u 0 → converges u 1",
 "Does the conclusion specify zero as the limit?", False),
("The union of two sets of reals contains the first set.",
 "( For every set A ( For every set B ( ( A union B ) contains A ) ) )",
 "∀ A B : Region, ∀ x, A x → A x ∨ B x",
 "Must the two sets be disjoint?", False),
("Every real number in the intersection of two sets belongs to the second set.",
 "( For every set A ( For every set B ( For every real x ( ( x is in ( A intersection B ) ) implies ( x is in B ) ) ) ) )",
 "∀ (A B : Region) (x : ℝ), (A x ∧ B x) → B x",
 "Does the hypothesis require membership in both sets?", True),
("For real functions f and g, applying g and then f at zero yields f of g of zero.",
 "( For every function f ( For every function g ( ( ( f after g ) at 0 ) equals ( f at ( g at 0 ) ) ) ) )",
 "∀ f g : MapR, (f ∘ g) 0 = f (g 0)", "Is f applied first on the left?", False),
("Any two real functions have the same expected value under every finite probability law on the real line.",
 "( For every law P ( For every function f ( For every function g ( ( expectation of f under P ) equals ( expectation of g under P ) ) ) ) )",
 "∀ (P : Law) (f g : MapR), expectation P f = expectation P g",
 "Is the same probability law used on both sides?", True),
("Under any finite law on the real line every event has probability at most one.",
 "( For every law P ( For every set A ( ( probability of A under P ) is at most 1 ) ) )",
 "∀ (P : Law) (A : Region), probability P A ≤ 1", "Is equality with one allowed?", True),
("Under any finite law on the real line every event has strictly positive probability.",
 "( For every law P ( For every set A ( 0 is below ( probability of A under P ) ) ) )",
 "∀ (P : Law) (A : Region), 0 < probability P A", "Does zero meet the claimed bound?", False),
("Every global minimizer of a real function over a set S belongs to S.",
 "( For every function f ( For every set S ( For every real x ( ( x minimizes f on S ) implies ( x is in S ) ) ) ) )",
 "∀ (f : MapR) (S : Region) (x : ℝ), minimumOn x f S → S x",
 "Does the claim assert existence of a minimizer?", False),
("Every real function attains a global maximum on every set of reals.",
 "( For every function f ( For every set S ( There exists real x ( x maximizes f on S ) ) ) )",
 "∀ (f : MapR) (S : Region), ∃ x, maximumOn x f S",
 "Does the statement include the empty set?", True),
]

def layout(s):
    return s[2:-2].replace("( ", "(").replace(" )", ")")

def metrics():
    print("compact characters", sum(len(layout(row[1])) for row in items))
    for i, name in enumerate(["ordinary", "controlled"]):
        words = [len(row[i].replace("(", "").replace(")", "").split()) for row in items]
        print(name, "words", sum(words), "median", statistics.median(words),
              "characters", sum(len(row[i]) for row in items))
    levels = []
    for _, s, *_ in items:
        depth = high = 0
        for c in s:
            depth += (c == "(") - (c == ")")
            high = max(high, depth)
        levels.append(high)
    print("peak nesting", max(levels), "median", statistics.median(levels))

def mode_for(i, code):
    # Complementary forms, three yes and three no keys per condition.
    return (i in (0, 3, 4, 7, 8, 10)) != bool(code % 2)

def pilot(code, dest):
    rng = random.Random(code // 2)
    order = list(range(len(items)))
    rng.shuffle(order)
    print("Read for meaning, even if the claim is false. Use y, n, or ? for unsure.")
    print("All sets are sets of reals, functions map reals to reals, sequences are real.")
    print("Laws are finite probability distributions on reals. Minima and maxima are global and feasible.")
    print("Below is strict. Contains allows equality. A quantifier governs its entire group.")
    input("Press return to begin. ")
    with Path(dest).open("x") as out:
        for i in order:
            mode = mode_for(i,code)
            row = items[i]
            start = time.monotonic()
            print("\n" + (layout(row[1]) if mode else row[0]))
            ans = input(row[3] + " ").strip().lower()
            while ans not in ("y","n","?"):
                ans = input("y/n/? ").strip().lower()
            elapsed = time.monotonic() - start
            ease = input("Ease of understanding (1 hard to 5 easy) ")
            while ease not in list("12345"):
                ease = input("1–5 ").strip()
            print(json.dumps(dict(item=i, code=code, controlled=bool(mode), answer=ans,
                  correct=ans==("y" if row[4] else "n"), seconds=elapsed, ease=int(ease))),
                  file=out, flush=True)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", type=int)
    ap.add_argument("--out", default="responses.jsonl")
    args = ap.parse_args()
    if args.pilot is None:
        metrics()
    else:
        pilot(args.pilot, args.out)
