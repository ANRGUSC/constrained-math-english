# Fifty-paper research expansion

[Controlled texts](research50.cme) · [Vocabulary](research50.lex) · [Mathematical glossary](RESEARCH50-GLOSSARY.md) · [Source pins and theorem index](research50.json) · [Replay driver](research50.py) · [Replay receipt](research50-results.json) · [Readability review](READABILITY.md)

## Corpus design

The 50 new papers are from the public [Formal Papers 2025 collection](https://github.com/google-deepmind/formal-papers-2025), pinned at commit `c35046c6f54f42487dcdc813a46d326f771723eb`. Starting with a seeded sample of 400 metadata records (seed 20261217, restricting to projects with at most seven Lean source files), we purposively selected projects for mathematical and formal-definition diversity and tractable replay. These cover 26 primary arXiv categories and 41 categories including cross-listings. The development set deliberately includes supporting lemmas, rather than claiming to translate every theorem of a paper. The source collection consists of AI-generated adaptations; source authors need not have approved or even seen these formalizations. The Lean declarations were visible throughout drafting, so this is **not** a blind manuscript-to-Lean experiment and not an evaluation of existing formalizations' fidelity to original papers. The exact slices of selected declarations and needed definitions are recorded in the manifest, not copied wholesale into this project.

## Results

The 2026-12-17 development run used Lean 4.36.0 and the project's locked Mathlib version.

| Replay group | Papers | Standalone readings | Exact comparisons | Edited controls rejected by reflexivity |
| --- | ---: | ---: | ---: | ---: |
| geometry | 5 | 10 | 10 | 1 |
| scalar | 7 | 13 | 13 | 1 |
| matrix | 3 | 4 | 4 | 1 |
| finite | 2 | 4 | 4 | 1 |
| logic | 3 | 4 | 4 | 1 |
| algebra-1 | 8 | 8 | 8 | 1 |
| algebra-2 | 7 | 8 | 8 | 0 |
| analysis-1 | 8 | 8 | 8 | 1 |
| analysis-2 | 7 | 7 | 7 | 1 |
| **Total** | **50** | **66** | **66** | **8** |

Both independent compiler implementations produced identical expression text for all 66 readings. For each reading, Lean replayed the selected original theorem proof and established definitional equality of the translated proposition with that theorem's type. All original theorem and comparison axiom reports (132 reports) were limited to propositional extensionality, classical choice and quotient soundness. No sorryAx or additional axiom was accepted. All eight deliberate edits remained well-typed but the equality obligation could not be closed by reflexivity; they include strictness, assumption, binary bound, temporal operator and inverse changes. The controls test non-identical Lean types only, not the incompleteness or falsity of the altered mathematical claims. The complete receipt binds the compiler, dictionary, corpus, manifest, replay script, toolchain and dependency lock, and records all generated module hashes and axiom reports.

The replay required selecting appropriate standard imports, restoring the original local mathematical contexts, and marking a classically defined active-index set as noncomputable in the extracted section. No selected theorem statement or proof body was edited. Original files and repositories remain unmodified. The timed final replay completed in 60.4 seconds with Mathlib dependency caches already available; this is not end-to-end translation, model-token, or clean-install timing. Some Mathlib modules had to be built earlier. The previous 42-reading/20-paper frontier replay also passed after the compiler update. Overall, the four development sets now cover **79 distinct papers, 183 standalone readings/sections and 184 exact comparisons** (the initial corpus includes compound wrappers and one unproved conjecture).

## Language additions

- 118 new fixed vocabulary entries, including reusable definitions and typed binder templates for groups, subgroups and quotient cosets; actions and stabilizers; countable types, free algebras and prime subfields; open subsets, indexed intersections and infima; graph paths and Cayley graphs; complex logarithms; Gram determinants; finite integer intervals; finite words and temporal formulas; probability spaces and integrability; polynomials, Euclidean vectors and matrix structure.
- English binder aliases for real, natural, rational and complex numbers, integers, Booleans, functions, subsets and finite index sets; conclusion labels via `Also: Name` and the synonym `Conclude`. Explicit dictionary binder phrases retain priority over aliases (for compatibility with old profiles). Both compilers recognize the same forms, and the existing Lean proof of uniqueness applies to all accepted documents in the expanded grammar.
- Deterministic reader view with local warnings about total operations, empty domains, normalization, and explicit project vocabulary definitions. The view shows the unmodified canonical text. It is **not** a second language to approve or a formal equivalence certificate.

The fixed dictionary may introduce domain-specific *definitions*, not aliases for a complete theorem statement. Before approving a text containing a new term, a human must understand and approve the mathematical definition as well as the proposition. Uniqueness for fixed text and fixed dictionary does not prove the original paper's intended mathematical meaning. A genuinely unseen paper-first evaluation and an actual human comprehension study are next steps.

## Reproduce

Use a trusted checkout of CME and pinned Lean/Mathlib. The corpus and compiler agreement tests use only Lean core and Python:

```sh
python books/test_research50.py
python books/check.py --profile research50 --document books/research50.cme
python books/reader.py --profile research50 --id ProjectionPythagoras
```

For a complete replay, acquire the trusted source repository; no scripts from it are needed. Check the pin and inspect the manifest's extracted fragments before replay.

```sh
git clone --filter=blob:none https://github.com/google-deepmind/formal-papers-2025.git ../formal-papers-2025
git -C ../formal-papers-2025 checkout c35046c6f54f42487dcdc813a46d326f771723eb
lake env python books/research50.py ../formal-papers-2025 --receipt /tmp/research50-results.json
```

The optional `--paper ID` and `--group NAME` arguments restrict replay to a subset. `--emit DIRECTORY` exports generated Lean modules without running or certifying them. A partial receipt must not be substituted for the full receipt.

## Paper inventory

The paper links are to the source edition, and counts refer only to selected readings in this corpus.

| arXiv paper | Primary category | Readings |
| --- | --- | ---: |
| [A federated Kaczmarz algorithm](https://arxiv.org/abs/2505.09061v1) | math.NA | 2 |
| [Travelling-wave solutions and solitons of KdV, mKdV and NLS equations](https://arxiv.org/abs/2508.18994v1) | math-ph | 2 |
| [Mutual compatibility/incompatibility of quasi-Hermitian quantum observables](https://arxiv.org/abs/2505.00791v1) | math-ph | 2 |
| [A simpler Gaussian state-preparation](https://arxiv.org/abs/2508.03987v1) | quant-ph | 2 |
| [Matrix inversion polynomials for the quantum singular value transformation](https://arxiv.org/abs/2507.15537v1) | quant-ph | 2 |
| [Krylov Polynomials and Quantum Query Complexity](https://arxiv.org/abs/2510.11786v2) | quant-ph | 2 |
| [Numerical evaluation of Gaussian mixture entropy](https://arxiv.org/abs/2503.14047v2) | cs.IT | 1 |
| [On Syntactical Simplification of Temporal Operators in Negation-free MTL](https://arxiv.org/abs/2509.10146v1) | cs.LO | 1 |
| [Active Learning of Upward-Closed Sets of Words](https://arxiv.org/abs/2504.21429v1) | cs.FL | 1 |
| [Nyldon Factorization of Thue-Morse Words and Fibonacci Words](https://arxiv.org/abs/2507.23659v2) | cs.DS | 2 |
| [VQhull: a Fast Planar Quickhull](https://arxiv.org/abs/2510.09417v1) | cs.CG | 2 |
| [Expected Cost of Greedy Online Facility Assignment on Regular Polygons (v3)](https://arxiv.org/abs/2512.00506v3) | cs.DS | 2 |
| [Minimum Riesz s-Energy Subset Selection in Ordered Point Sets via Dynamic Programming](https://arxiv.org/abs/2502.01163v3) | cs.DS | 2 |
| [Product Depth for Temporal Point Processes Observed Only Up to the First k Events](https://arxiv.org/abs/2511.19375v1) | stat.ME | 2 |
| [Bayesian Conformal Prediction via the Bayesian Bootstrap](https://arxiv.org/abs/2508.01418v1) | stat.ME | 1 |
| [Dependency-Aware Shrinkage Priors for High Dimensional Regression](https://arxiv.org/abs/2505.10715v1) | stat.ME | 2 |
| [A stochastic noise model based excess noise factor expressions for staircase avalanche photodiodes](https://arxiv.org/abs/2506.14722v1) | eess.SP | 2 |
| [Implementing Finite Impulse Response Filters on Quantum Computers](https://arxiv.org/abs/2501.10166v1) | eess.SP | 2 |
| [Compatibility of Multiple Control Barrier Functions for Constrained Nonlinear Systems](https://arxiv.org/abs/2509.04220v1) | eess.SY | 1 |
| [Velocity Distribution and Diffusion of an Athermal Inertial Run-and-Tumble Particle in a Shear-Thickening Medium](https://arxiv.org/abs/2507.12313v1) | cond-mat.stat-mech | 2 |
| [Small Composite Numbers in Orbits of Linear Maps](https://arxiv.org/abs/2508.18305v1) | math.NT | 1 |
| [A $2$-Regular Sequence That Counts The Divisors of $n^2 + 1$](https://arxiv.org/abs/2510.22805v1) | math.NT | 1 |
| [The Index Problem for Subgroup Intersections](https://arxiv.org/abs/2511.22750v1) | math.GR | 1 |
| [Green relations over finite monoids of $G$-equivariant functions](https://arxiv.org/abs/2503.14511v2) | math.GR | 1 |
| [On Cellular Automata](https://arxiv.org/abs/2502.19372v1) | math.GR | 1 |
| [Countable separation property for associative algebras](https://arxiv.org/abs/2510.25455v1) | math.RA | 1 |
| [Joins of closed sublocales are not always a coframe](https://arxiv.org/abs/2510.00987v2) | math.GN | 1 |
| [On Fixed Point Theorems in Bipolar Metric Spaces Involving Polynomial-Type Contractions](https://arxiv.org/abs/2508.05566v1) | math.GN | 1 |
| [Remarks on Fixed Point Assertions in Digital Topology, 11](https://arxiv.org/abs/2512.15975v1) | math.GT | 1 |
| [Equilateral n-gons in planar integer lattices](https://arxiv.org/abs/2512.07839v1) | math.MG | 1 |
| [Centroids of sections of convex bodies and Lusternik-Schnirelmann category](https://arxiv.org/abs/2511.22393v1) | math.MG | 1 |
| [Almost sure linear independence of absolutely continuous Hilbert space-valued random vectors with respect to a special class of Hilbert space probability measures](https://arxiv.org/abs/2502.18908v2) | math.FA | 1 |
| [Ridge Kernel Averaging and Uniform Approximation](https://arxiv.org/abs/2508.17410v1) | math.FA | 1 |
| [Principal Non-singularity of Fourier Matrices on $\mathbb Z_p \times \mathbb Z_q$ and $\mathbb Z_2^k \times \mathbb Z_q$](https://arxiv.org/abs/2505.01189v3) | math.CA | 1 |
| [A Unifying Integral Representation of the Gamma Function and Its Reciprocal](https://arxiv.org/abs/2506.12112v2) | math.CV | 2 |
| [Designing optimal dual frames for $\ell^p-$average error optimization](https://arxiv.org/abs/2508.07158v1) | math.FA | 1 |
| [Random Processes with Stationary Increments and Intrinsic Random Functions on the Real Line](https://arxiv.org/abs/2501.15680v2) | math.PR | 1 |
| [A study of the Antlion Random Walk](https://arxiv.org/abs/2503.12775v3) | math.PR | 1 |
| [Cantor's Non-Equinumerosity Theorems, Inductively](https://arxiv.org/abs/2510.15321v3) | math.LO | 1 |
| [Knapsack with compactness: a semidefinite approach](https://arxiv.org/abs/2504.17543v2) | math.OC | 1 |
| [Kac-Stroock type approximations for the Brownian motion](https://arxiv.org/abs/2511.17281v1) | math.PR | 1 |
| [Integrable nonlinear oscillators with polynomial invariants: construction, Poincare geometry, and an analytic stability boundary](https://arxiv.org/abs/2510.24080v1) | math.DS | 1 |
| [Heteroclinic Connection in a Nicholson's delayed model with Harvesting term](https://arxiv.org/abs/2505.11657v1) | math.DS | 1 |
| [A note on logarithmic mean equicontinuity](https://arxiv.org/abs/2502.04610v2) | math.DS | 1 |
| [Detecting transitions from steady states to chaos with gamma distribution](https://arxiv.org/abs/2506.10724v1) | math.PR | 1 |
| [Similarity Solutions of Shock Formation for First-order Strictly Hyperbolic Systems](https://arxiv.org/abs/2511.00672v2) | math.AP | 1 |
| [Sharp Gagliardo-Nirenberg inequality and logarithmic Sobolev inequality on integer lattices](https://arxiv.org/abs/2511.00393v1) | math.AP | 1 |
| [Bilateral base-extension semantics](https://arxiv.org/abs/2505.01593v1) | math.LO | 1 |
| [On the lattice property of the Koopman operator spectrum](https://arxiv.org/abs/2507.23498v1) | math.DS | 1 |
| [The Poisson's Problems on graphs](https://arxiv.org/abs/2505.17289v1) | math.AP | 1 |
