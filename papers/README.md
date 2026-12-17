# Two-paper development benchmark

This page preserves the original baseline. See [the document-language extension](../books/README.md) for the subsequent full readings.

[Read the 21 translations and their limitations](READINGS.md). Every heading links to the original TeX. [The manifest](manifest.json) binds each block and target file by SHA-256. We use the ten explicitly labeled theorem, lemma, proposition and corollary blocks in the TINA v3 submission, including both technical appendix results, and eleven Markov blocks, including the open dispersion conjecture. TINA has other formal results outside this selection.

These examples were available during development. The translation author saw both sources. This is a regression suite. It gives no out-of-sample estimate of semantic fidelity, no evidence of reader comprehension and no autonomous translation rate. Neither source repository is modified.

## Development results

| Paper | Closed | With Lean context | Partial with target | Open without target | Reconstructed declarations |
| --- | ---: | ---: | ---: | ---: | ---: |
| TINA | 2 | 5 | 3 | 0 | 13 |
| Markov | 0 | 2 | 8 | 1 | 14 |
| Total | 2 | 7 | 11 | 1 | 27 |

In separate successful local runs the Lean subprocess took 33.68 seconds for TINA and 89.66 seconds for Markov, including dependency elaboration. These are single observations with a warm Mathlib cache and varying concurrent load. The runs do not measure translation time. We require a printed axiom report per reconstructed declaration and per assembled target and reject sorry. The Markov replay initially timed out in Four.objective_continuous even at two million heartbeats. The temporary replay now supplies the implicit function argument to Continuous.comp in that proof. All statement bodies are unchanged. The pair outline also needed the original PairChannel namespace opened.

## Reading longer statements

The two closed statements contain 180 and 179 alphanumeric tokens, respectively. Both reach 21 nested parentheses in compact form. The [line layout](layout.py) displays each leading quantifier, definition and assumption separately, retaining the order of dependencies. It reduces the maximum visible nesting to 6 for C15 and 9 for C16. For C19b it falls from 22 to 12. Before display, Python expands the lines and checks equality of the canonical spelling and proposed tree. Use the expandable controlled text for verification. The line display is a reading aid outside the Lean parser. These measurements describe syntax only. A paired reader study should test recognition of scope, binding and boundary cases as well as elapsed reading time.

## Evidence levels

1. A **closed** reading carries all quantifiers, hypotheses and conclusions in CME. For C16, the interpreter reduces to the locked definition. For C15, the interpreter reduces to an expanded statement. A separate two-way Lean proof packs the hypotheses into SmoothCurves and derives feasibility of an interior point. Both use the formalization's gain formulation. Changing a regret minimization to gain maximization requires a positive baseline, which the [section explicitly assumes](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L698-L708). [Gain.lean](Gain.lean) proves both comparison equivalences on a feasible set and gives a counterexample to the general reduction at zero baseline. The section also stipulates zero delay at zero. The C15 reading follows the more general smoothness hypotheses of the Lean target and does not require that normalization. These are statement checks. We have not certified author intent.
2. A **contextual** reading represents a conclusion in CME with a separate typed Lean context. It preserves parameters, assumptions and bindings to model definitions. The spelling proof checks the exact canonical phrase. The assembly elaborates only if the open reading succeeds. Lean checks the whole assembled proposition by reflexivity against the corresponding statement. C19 also needs the closed comparative statics result C19b. No context can be discarded. In particular the set Limits in the Markov bound quantifies over optimal families, and Gap in the converse uses the actual operational and constrained rates. A context may carry substantial mathematics and requires separate review.
3. A **partial** reading checks a formula in an explicit free-variable environment. It captures only the stated part. These formulas are never installed as theorems. No arithmetization of a matrix or an encoded finite random variable is automatically a valid model reduction.
4. A **reverse outline** separates quantifiers, implications, conjunctions, alternatives and definitions in an existing Lean statement. Each operator consumes its indented children, with If denoting implication. Mathematical leaves, binder types and some nested syntax stay in Lean between angle quotes. Reconstruction is tested against the pinned declaration by reflexivity. This is a deterministic reverse view, derived entirely from Lean, and cannot count as an independent translation. The conjecture has no target. The three- and four-symbol wrappers each have two additional component outlines.

The closed and contextual route checks the specific typed expressions by reduction. It does not obtain equivalence merely because two propositions have proofs. For a fixed context, the uniqueness proof refers to the same definitions, syntax and profile. [Outline.lean](../RosettaMath/Outline.lean) proves lossless decoding and unique structure for every encoded stream of tagged outline lines. The test checks the encodings for all 27 declarations. Tokenization, indentation, interpretation of opaque Lean payloads and translation from prose are outside this structural theorem. Line wrapping in the displayed CME preserves the proposed token sequence, verified before generating the report.

## Replay

Use Python 3.10+, the repository toolchain and two clean trusted checkouts. Run from the CME root. Exact pins are checked before reading the sources. Benchmark replay combines trusted Lean modules into temporary sections, retaining their imports from Mathlib, in dependency order. It does not run a Lake build in either paper project. Never run it on untrusted projects. The experiment re-elaborates statements on Lean 4.36.0. The historical Markov project used 4.33.1. Neither paper's historical proof binaries or audit receipts are replaced.

```bash
git clone https://github.com/ANRGUSC/TINA.git ../TINA
git -C ../TINA checkout fb39d6f615e823e8fa8d620932bdaad3f6a18ab7
git clone https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas.git ../markov
git -C ../markov checkout 43e9c0b1556e4fee4560b6154cd3cd470ec18f9f
lake exe cache get
lake build RosettaMath.Receipt
lake env lean papers/Gain.lean
python papers/structure.py ../TINA ../markov
python papers/test.py
python papers/benchmark.py ../TINA ../markov --check both
```

Omit the check option to compare the manifest and report only. Use the freeze option only when intentionally revising the dataset. For small installations fetch only the Mathlib imports in Research.lean and the generated modules from replay.py. The default package and arithmetic verifier have no dependency on these experiments.

## Research priorities

* Formalize typed families indexed by finite words, stochastic kernels, normalized probabilities, conditional expectations and integrability. Preserve independence under the actual joint law.
* Support finite sums with explicit empty ranges, optimal support, sorted groups, asymptotic remainder bounds and derivatives at regime boundaries. Keep track of per-symbol and per-block units.
* Review the pair threshold overlap and prefix guard in the recurrence with the authors. Separate stronger endpoint statements from contradictions. For the conjecture, an expression for its leading term has no implication for the little-o claim.
* Have independent readers translate held-out manuscripts before seeing Lean. Evaluate interpretation errors and time on longer passages with and without the formal context.

TINA definitions and excerpts retain the [original license](TINA-LICENSE). Source links and statement names identify the corresponding Markov material.
