# A controlled mathematical document language

[Read both books](READ.md) · [Independent simulated reader reviews](REVIEW.md) · [Lean grammar and theorem](../RosettaMath/Book.lean)

This profile adds multiline reasoning about mathematical statements. It supports families of varying dimensions, probability spaces, conditional means, finite words, channel optimization, asymptotics, derivatives, finite sums, almost-sure equality and order of quantifiers. Symbols are standard mathematical notation within controlled English sentences. The vocabulary is deliberately technical. It assumes familiarity with the mathematics.

[Engineering examples and replay](ENGINEERING.md) extend the vocabulary to seven more projects. The bounds in **For every k from n** and **There exists k through n** include n. **Above** and **below** are strict. These four forms work with both quantifiers. The bound and body determine the variable type, so use asReal(0) for real thresholds. Sums group their entire final argument.

[Twenty-paper expansion](FRONTIER.md) provides variable-independent typed binder templates, dependent domains, finite subsets and products, modular congruence, almost-everywhere conditions and derivative-composition bounds.

[Fifty-paper research expansion](RESEARCH50.md) extends the domain vocabulary from 50 pinned research projects, with [two independent simulated readability reviews](READABILITY.md) and a [mathematical glossary](RESEARCH50-GLOSSARY.md). In the research50 profile, for instance, `For every real number x` is equivalent to `For every x as real`, and `For every function f from A to B` to `For every f as functions(A,B)`. Use `Conclude` or `Show` and label an indented conjunction branch with `Also: Label`. Labels must contain only ASCII letters, digits, spaces and hyphens. The compiler treats labels as ordinary Also and legacy explicit binder entries take precedence over aliases. Use `python books/reader.py --profile research50 --id ProjectionPythagoras` for a mathematical reading aid alongside the canonical source. The reading aid is not certified; submit the exact canonical source with its pinned glossary for review.

## Development results

| Paper | Manuscript claims with complete text | Compiled sections | Existing Lean declarations matched by reflexivity | Open conjectures without a prior target |
| --- | ---: | ---: | ---: | ---: |
| TINA | 10 of 10 | 13 | 13 | 0 |
| Markov | 11 of 11 | 13 | 14 | 1 |
| Both | 21 of 21 | 26 | 27 | 1 |

In the recorded Lean 4.36.0 development replay, the two compilers produced identical expression text on all 26 sections. The kernel accepted all 27 definitional comparisons for the 20 claims with existing targets. Several claims have more than one component. In particular the three- and four-symbol claims each have two component statements plus a conjunction. The Markov conjecture elaborated without a proof. [Dispersion.lean](Dispersion.lean) separately proves the scaled-limit and little-o formulations equivalent for nonnegative V and the n+1 path indexing. This equivalence does not establish the limit. The printed axiom reports for the comparisons used only propositional extensionality, classical choice and quotient soundness.

During development the checker rejected seven TINA comparisons because the measurable space was bound after finiteness instances. Grouping the underlying types first restored the exact binder order. Two unresolved namespace references in the Markov dictionary also broke three comparisons including one wrapper. Both references have been qualified. The original papers and their proofs remain unchanged. The first lexical profile's two closed readings and the earlier partial exercises remain available in [the baseline](../papers/README.md).

[Content bindings](bindings.json) record the paper editions, source block digests, text, expressions, comparison targets, files and generated comparison suffixes. The test recomputes these digests. They detect drift and do not replace replay. Regenerate with `python books/manifest.py` only when intentionally updating the corpus. The tests also perturb seven scope, domain or formula choices and confirm distinct outputs. Those are sensitivity tests, not a measured semantic detection rate.

## What standalone means here

All variables, restrictions and conclusions are written in the book. There is no free-variable environment, embedded Lean passage, target-statement reference or per-claim Lean assumption block. The compiler consumes only a text segment and the fixed common and subject vocabularies. Identifiers such as C07 are external labels. Changing a label never changes the compiler's translation. A statement can depend on defined mathematical terms, just as a statement about continuity requires a definition of continuity.

There are two important qualifications.

* These are domain extensions. The machine meanings of words such as stationaryPrediction and optimalPrior use the mathematical definitions in the pinned paper libraries. The glossaries explain these in English. A person can read the books without installing Lean. The kernel replay requires those libraries. This is not a claim that every definition has been independently rederived in a universal elementary language.
* Both source papers and existing Lean work were visible to the translator. This is a development corpus with hand-written translations. It does not measure blind paper-to-language accuracy. Author review is still necessary. In particular, the exact definitions, the scope of section assumptions and stronger formal endpoints require scrutiny.

## Syntax

Each segment starts with a hash and an external identifier. One blank line separates segments. The body is an ordered list of lines. Indent two spaces under **Also**. At a given level, a leading binder, assumption or definition scopes over the whole remaining suffix. A **Show** or completed **Also** group conjoins with the remaining suffix, associating to the right. Conjunctions are explicit in scope even when two subclaims start with different quantifiers. A prefix without a body or an empty group fails.

```text
For every D as real
Assume 0 ≤ D
There exists x as real
Show x = D
Also
  For every y as real
  Assume x < y
  Show D < y
```

Variable names are ASCII letters optionally followed by digits. Counts are unsigned decimal literals. Calls use parentheses and commas. The tables in common.lex, tina.lex and markov.lex are versioned language definitions, never supplied by a document. The left column is the token, the right column its Lean expansion. Entries beginning with @ are binder phrases with a tab separator. Dollar-number slots in templates refer to arguments. Ordinary names generate applications. The reader guide specifies the operators. The printed infix tokens are parsed by Lean in the pinned environment. The language does not admit arbitrary source identifiers, tactics, quoted strings or imports. Only use trusted dictionaries, checkouts and toolchains.

## Guarantees and trusted boundary

The Lean compiler first tokenizes expressions and translates their calls and operators. It then combines lines into scopes and propositions. The inductive **Reads** relation specifies how each line consumes the stack for the rest of the document. Lean proves the executable fold agrees with that relation for all inputs, that acceptance is equivalent to a complete reading, and that any two complete readings of the same body under one dictionary produce identical Lean expression text. This proves uniqueness in the specified grammar. Distinct sentences can denote the same proposition.

Compilation runs as a Lean program. The portable Python translator independently traverses scopes from the opposite direction. We require byte agreement for every segment. The checker then elaborates the output under the pinned mathematical definitions. For existing targets the proof obligation is definitional equality by reflexivity. The two compound Markov wrappers use conjunctions of translated components. Each conjecture check elaborates a proposition and audits its axioms without asserting its truth. Running the compiler and handing its output to the elaborator remain execution steps. The kernel does not certify the English glossary, the correspondence between source prose and definitions, or the implementation of the Lean elaborator. No equality here is obtained by proving the two sides separately and invoking propositional extensionality.

## Run

Use Lean 4.36.0 and Python 3.10 or later from the repository root.

```bash
lean RosettaMath/Book.lean
python books/test.py
python books/check.py
```

These checks do not require Mathlib. Further offline corpus checks are `python books/test_engineering.py`, `python books/test_frontier.py`, and `python books/test_research50.py`. For Mathlib-backed replay see the corresponding corpus guides. To compile a new document, put a heading such as `# Example` above the example body in a text file. Run `python books/check.py --document example.cme --profile tina` or use the markov profile. The two compilers must agree. This step produces a candidate Lean expression. Its types and names must still be checked in the appropriate model namespace. No raw user text is executed as Lean. For a kernel replay, follow [the pinned checkout instructions](../papers/README.md#replay) with the original repositories alongside this checkout. Then run

```bash
lake env lean books/Dispersion.lean
lake env python books/check.py --tina ../TINA --markov ../markov --check both
```

An optional `--export DIRECTORY` writes the generated Lean suffixes for inspection in a dedicated directory. The checker reads the trusted dependencies and declarations in temporary files. It preserves the earlier replay's explicit function argument in the Markov continuity proof for Lean 4.36.0. The original toolchain for Markov was 4.33.1. This replay does not replace previously published proof receipts. Regenerate the reading guide with `python books/guide.py` after an intentional edit. Keep the document, dictionaries, compiler, paper revisions and toolchain version together when recording approvals.
