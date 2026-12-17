# Independent readability review

Two AI reviewers independently read existing CME examples as mathematically trained readers with no Lean knowledge. They were asked to interpret the statements, identify ambiguities and propose improvements without using Lean or reading each other's findings. These are simulated reader assessments, not measurements from human participants and not semantic correspondence certificates. They reviewed the pre-expansion corpus; their later work translating new source declarations was a separate task.

## Findings

| Dimension | Reviewer A (16 selected readings) | Reviewer B (20 selected readings) |
| --- | --- | --- |
| Quantifiers and scope | Explicit assumptions and indentation are helpful; distinguish branches and dependencies | Explicit structure is a strength; long nested expressions make dependencies harder to trace |
| Mathematical notation | Function-call chains obscure familiar mathematical notation | Two readings immediately understandable, 16 reconstructible with the glossary, two needed further clarification |
| Domain and edge cases | Make division, natural subtraction, log, square root, empty domains, and measure normalization visible locally | Especially concerned about the exact ordered partition definition and weighted variance under an unnormalized measure |
| Vocabulary | Some expressions read like programming syntax; declare domain terminology precisely | Use recognizable notation and expand project definitions where helpful; do not hide mathematical restrictions |

Examples that caused difficulty include PredecessorCount, BackwardGrowth, MatrixParseval, PolynomialAvoidance, MixtureTotal, DerivativeComposition and WeightedVariance. Both reviewers distinguished readability from trustworthiness: a statement may be syntactically intelligible while a domain convention or opaque definition makes approval unsafe. B found SquarePower and ExponentialChord particularly accessible.

## Changes made in response

1. Standard typed English binders, e.g. **For every real number x**, **For every natural number n**, **For every function f from A to B**, **For every finite subset S of V**. Typed variable order is unchanged. Older spellings remain valid.
2. **Conclude** is a synonym of **Show**. An **Also: label** line marks a separately indented conclusion branch. The label contains only ASCII letters, digits, spaces or hyphens; it never contributes to the mathematical proposition.
3. A deterministic reading aid displays the controlled source alongside familiar notation for quantifiers, sums, powers, maps, sets, norms and absolute values, and includes notes about potentially consequential conventions. Run `python books/reader.py --profile research50 --id RieszEnergyComparison`. It is not a semantic translator or a certified replacement for canonical CME. Its output must not itself be approved in place of the canonical source.
4. More precise definitions of ordered finite partitions, measure independence and variance in the earlier corpus, and mathematical glossaries for the new corpus. For example, even a theorem using `variance` of a variable under a measure need not assert that the measure has mass one. For measure spaces, document whether the probability normalization is present.
5. Retain explicit mathematical domains, including formal typeclass and universe constraints, when they affect Lean correspondence. The reading aid explains these constraints rather than quietly dropping them.

For example:

```text
For every real number l
Conclude reciprocal(1 + l ^ 2) in rightClosed(0,1)
Also: Strict case
  Assume l ≠ 0
  Conclude reciprocal(1 + l ^ 2) < 1
```

The first conclusion is unconditional for real l; the second applies only to nonzero l. The typed compiler accepts both this form and the original canonical binder/Show/Also spellings. The general Lean uniqueness theorem applies to the expanded grammar. Neither a polished rendering nor agreement among reviewers proves faithfulness to an unrestricted manuscript.

## Proposed human experiment

Recruit mathematically trained participants who have never used Lean; include different disciplines and levels of mathematical training. Randomize and counterbalance presentation of source-paper prose, canonical CME and CME with reading aids. Give each participant disjoint statements to prevent memory effects. Use independent mathematical graders, blinded to presentation, to score reconstructed propositions and critical interpretation errors (missing restrictions, incorrect quantifier order, reversed implications, totalization, etc.). Record completion time, confidence, glossary usage and correction after checking. Report per-statement and per-participant results, confidence intervals accounting for clustering, and failure analyses rather than averaging away difficult statements. Use a frozen set of unfamiliar papers to evaluate future language changes. No such human evaluation has yet been conducted.
