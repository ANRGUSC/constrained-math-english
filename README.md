# Constrained Math English

**Constrained Math English is a new constructed language (conlang) designed to make mathematical statements understandable to people and translatable one-to-one into Lean.** Its vocabulary follows mathematical English. Explicit grouping and typed variables show readers which assumptions apply and how the quantifiers depend on one another.

Here, **one-to-one** means that each accepted statement has exactly one formal reading under a fixed language version and its definitions. Lean checks that reading. Different phrasings can still express the same proposition. A mathematician reviewing a translation from a paper must still decide whether it captures the author's intent.

## Fifty further papers across research mathematics

[Explore 66 new standalone readings from 50 papers](books/RESEARCH50.md) spanning 26 primary arXiv categories, including abstract algebra, topology, probability, optimization, temporal logic, quantum mathematics, and differential equations. Both compilers agree and Lean accepts all 66 exact proposition comparisons to selected pinned declarations. Together the development corpora cover **79 papers, 183 controlled sections/readings and 184 exact comparisons** (including compound comparisons and one open conjecture). These are selected formalization-backed examples, not whole-paper coverage or blind manuscript fidelity.

[Read the two independent simulated mathematician reviews](books/READABILITY.md). The new English binder spellings, labeled conclusions, mathematical glossaries and deterministic [reading aid](books/reader.py) respond to both reviewers' feedback. Actual human comprehension has not yet been measured.

## Earlier twenty-paper expansion

[Explore 42 additional standalone readings from twenty papers](books/FRONTIER.md), including graph algorithms, finite-set optimization, coding theory, certified numerical analysis and abstract algebra. The two compilers agree on all 42 and Lean checks each against the pinned theorem type. One proof replay uses a documented proof-only Mathlib compatibility patch.

## Engineering examples

[Explore 49 statements from seven additional papers](books/ENGINEERING.md), including gradient stability, system identification, EV charging and online learning. The examples pair controlled texts with exact Lean proof revisions. They were written with the formalizations visible.

## Two research papers

[Read all 21 claims in the document language](books/READ.md) · [Grammar, checks and limits](books/README.md) · [Simulated reader evaluation](books/REVIEW.md)

This profile expresses complete statements with scoped quantifiers, assumptions, named mathematical objects and ordinary formulas. It uses a fixed subject vocabulary for each paper. No Lean snippets or external lists of variables are required in the reading. The formal definitions of the vocabulary come from the pinned mathematical libraries. These examples were developed using the papers and their existing formalizations. One statement is an open conjecture.

## An example

> For every function f (For every set S (For every real x ((x minimizes f on S) implies (x is in S))))

The corresponding Lean statement is

```lean
∀ (f : ℝ → ℝ) (S : ℝ → Prop) (x : ℝ), minimumOn x f S → S x
```

The definition of minimum requires feasibility. No minimum is asserted to exist. Changing the last universal to an existential changes the claim.

## Run

Version 0.1 retains the Lean module name `RosettaMath` for compatibility with existing proofs.

Use the pinned Lean 4.36.0 toolchain and Python 3.10+. The arithmetic profile and structural proof need only Lean core. Bash example

```bash
lean RosettaMath/Syntax.lean
python arithmetic.py $'For every natural number n.\nAssume (n is less than 4).\nThen (n is at most 4).'
```

The real profile adds pinned Mathlib. From a fresh checkout with Lake and the toolchain installed

```bash
lake exe cache get Mathlib.Basic.Real.Basic
lake build
python verify.py --compact 'For every function f (For every set S (For every real x ((x minimizes f on S) implies (x is in S))))' --save Reading.lean
lake env lean Reading.lean
lake env lean Examples.lean
python tests.py
python test_study.py
```

Use a new output file on each run. The verifier accepts data only. It emits a Lean target definition by evaluating the checked statement and proves a reading. To check an independently drafted target, follow [Examples.lean](Examples.lean) and supply that exact proposition to `denotes`. Require kernel reduction by reflexivity. Proving truth is a separate obligation. See the [manuscript translation skill](skills/paper-to-rosetta/SKILL.md).

## What Lean proves

* [Syntax](RosettaMath/Syntax.lean) defines arbitrary finite phrases made of words and nested groups. A clean word is nonempty and excludes whitespace and parentheses. The scanner consumes one phrase with arbitrary trailing input given enough fuel. Induction proves `parse (render p) = some p` for every clean phrase. Consequently two clean trees rendering to the same string are identical, before any type checking.
* [Meaning](RosettaMath/Meaning.lean) performs deterministic type checking and interpretation in a closed context. `check_iff` proves that success is equivalent to the existence of a clean tree rendering to that exact string with the given meaning. `uniqueMeaning` shows that any two certified meanings of one string agree. [Layout](RosettaMath/Layout.lean) extends uniqueness to compact text via deterministic normalization. Tests check the actual normalization of every study item.
* [Arithmetic](RosettaMath/Arithmetic.lean) preserves the distinct [Proof Rosetta](https://github.com/ANRGUSC/proof-rosetta) format. A valid witness must pass structural checks and be recovered by the Lean decoder from its own rendering. `text_injective` and `Controlled.unambiguous` prove uniqueness of valid documents and of their structured specifications. This is a checked acceptance criterion. We have no general decoder completeness theorem for every preliminary well-formed arithmetic tree. The decoder alone tolerates extra words and must always be paired with exact regeneration.

The structural proof uses Lean's standard axioms as reported by `#print axioms` (propositional extensionality, classical choice and quotient soundness). No generated proof uses native decision or a postulated parser law. Each profile is versioned separately by its source revision. Keep the profile, source, imports, toolchain and definitions fixed. Many distinct sentences can express the same proposition. Lean equality of propositions alone admits propositional extensionality. Use the unique syntax tree, clause review and definitional checks when statement identity matters. Neither profile proves what an author meant in free prose, that all readers agree, or that the theorem is true. Neither is a language for writing proofs.

## Research profile and paper benchmark

[Read the original partial TINA and Markov exercises](papers/READINGS.md) or [reproduce the experiment](papers/README.md). A standalone sentence, a conclusion with a separate typed model, a partial formula and an outline generated from existing Lean carry different evidence. The original papers stay intact.

The optional [research interpreter](RosettaMath/Research.lean) extends the real vocabulary. For example

> For every real x (Let f be (Map y to (square of y)) ((derivative of f at x) equals (2 times x)))

```bash
lake exe cache get $(awk '/^import Mathlib/{print $2}' RosettaMath/Research.lean)
lake build RosettaMath.Receipt
python research.py 'For every real x (Let f be (Map y to (square of y)) ((derivative of f at x) equals (2 times x)))' --save Derivative.lean
```

The command checks meaning only. Its Python tokenizer proposes a tree and canonical wording. Inspect that wording. Lean checks the exact canonical spelling, scope and denotation. The compact input is certified directly only when also checking the Lean normalization as in `Research.compact_exact`. The tree route avoids expensive repeated character processing. The separate open-formula route requires the same explicit context on both sides of the uniqueness theorem.

| Added forms | Meaning |
| --- | --- |
| `Let name be A (P)`, `Map x to A` | Nonrecursive definition, real function abstraction. A name is alphabetic and a bound variable is one letter. No shadowing. |
| `X divided by Y`, `X differs from Y` | Real division and inequality |
| `exponential of X`, `log of X`, `cosh of X`, `root of X`, `magnitude of X`, `negative of X`, `square of X`, `fourthPower of X` | Real exponential, natural logarithm, hyperbolic cosine, square root, absolute value, negation and powers |
| `lesserOf X and Y`, `greaterOf X and Y` | Minimum and maximum |
| `closed interval X to Y`, `open interval X to Y`, `nonnegatives` | Real intervals, nonnegative half-line |
| `derivative of F at X`, `derivative of F within S at X`, `F is C1 on S` | Ordinary or restricted derivative, continuous differentiability on a set |
| `X uniquely maximizes F on S` | X is feasible and strictly better than every distinct feasible point |
| `U is nonincreasing`, `U tends to X`, `U has liminf at least X` | Antitone sequence, filter limit, eventual strict lower bound for each real strictly below X |

These operations follow Mathlib conventions. Real division by zero, square root on negatives and the derivative where it does not exist have totalized values. Real.log uses the absolute value away from zero. Check the intended domain explicitly. Coverage of the mathematical language is independent of human readability.

## Real profile specification

Canonical syntax is one parenthesized phrase with exactly one ASCII space between every token, including parentheses. For example `( For every real x ( x equals x ) )`. Compact syntax drops the outermost pair, allows adjacent parentheses and treats them as separate tokens. The CLI restricts input to ASCII letters, digits, spaces and parentheses. No final period. Case matters. Each argument is one bound name, an unsigned decimal numeral interpreted in ℝ, or a parenthesized compound. Every nested compound has explicit grouping. There is no precedence convention or implicit coercion between sorts. The following schemas exhaust the forms. Uppercase metavariables stand for arguments, not literal names.

| Forms | Reading |
| --- | --- |
| `For every K x (P)`, `There exists K x (P)` | Bind one ASCII letter in the whole body. No repeated active name. K is real, function, sequence, set or law. |
| `X plus Y`, `X minus Y`, `X times Y` | Real arithmetic |
| `X equals Y`, `X is below Y`, `X is at most Y` | Equality, strict and non-strict real order |
| `not P`, `P and Q`, `P or Q`, `P implies Q`, `P iff Q` | Classical propositions, inclusive disjunction |
| `X is in S`, `S contains T`, `S equals T` | Real predicates, superset including equality, equality of predicates |
| `S union T`, `S intersection T`, `complement of S` | Union, intersection and complement in ℝ |
| `F at X`, `F after G` | Total real functions, evaluation and composition F ∘ G |
| `F is continuous at X`, `F tends to L at X` | Two-sided epsilon-delta continuity and punctured limit |
| `U converges to L` | Eventually within every positive radius for U from ℕ to ℝ |
| `X minimizes F on S`, `X maximizes F on S` | Membership and weak global order against every feasible competitor. Ties allowed. |
| `probability of S under D`, `expectation of F under D` | D is a finite list of real outcomes and nonnegative real masses summing to one. Duplicate outcomes add. Every real predicate is an event. |

Definitions are given directly in Lean. No bridge to every equivalent Mathlib API is assumed. General measures, higher-dimensional optimization and arbitrary named theories remain outside the closed language. Derivatives require the research profile.

## Arithmetic profile specification

One declaration per line, then zero or more `Assume P.` lines, then `Then P.` with no trailing newline. Use `For every natural number n.`, `There exists a natural number n.`, `For every integer n.` or `There exists an integer n.`. Declarations share one domain. No declarations means naturals. Distinct names use one ASCII letter followed by digits if desired. Quantifiers nest in written order outside the chain of implications. An existential before an assumption may permit a vacuous witness.

Atoms are declared variables, natural literals and the propositions True and False. Fully parenthesize each operation. Arithmetic operators are plus, minus, times, divided by, modulo and to the power (literal exponent through 128). Integer negation uses `(negative X)`. Comparisons use equals, differs from, is at most, is less than, is at least and is greater than. Logic uses not, and, or, implies and if and only if. Lean's natural subtraction truncates. Division and remainder are totalized. Check restrictions explicitly. [language.py](language.py) proposes trees from a wider input dialect. The exact verifier requires canonical spelling.

## Evaluation

See [the paired pilot](STUDY.md) for fixtures, measurements and human evaluation protocol. The executable test set checks 12 independent target expressions and their layouts plus 11 rejected inputs. These fixtures were hand authored together and are regression tests, not an independent sample of papers.

## Contributing

We welcome contributions, including AI-assisted work. See [CONTRIBUTING.md](CONTRIBUTING.md) for project-specific starting points and review guidelines.
