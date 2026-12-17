# Engineering mathematics in constrained English

[Read the 49 controlled texts](engineering.cme) · [Definitions in Lean notation](engineering.lex) · [Theorem index](engineering.targets) · [Exact revisions](engineering.lock)

These worked examples come from seven author repositories in [Moeller and Krishnamachari's study](https://arxiv.org/abs/2612.09157). We selected proof-bearing files across domains from the [replication archive](https://github.com/ANRGUSC/lean-engineering-study/tree/114bbe59813af965e37ba2250f256b8e3714ab26/artifacts). Selection and writing used the Lean sources. The counts describe the examples selected, including auxiliary lemmas. They do not estimate the fraction of the papers covered or measure blind translation accuracy.

## How to read a statement

Each assumption applies to the following lines in its block. Each **Also** opens a separate indented conclusion. Read **from** and **through** inclusively, **above** and **below** strictly. Natural numbers include zero. A sequence starts at zero. The notation functions(A,B) means all maps from A to B. A curve is a real function on the real line. A sum before T includes indices 0 through T−1, and is zero when T is zero. Division by zero gives zero in these formalizations.

For example, the energy drift bound says that if the measured and modified energies differ by at most d at the two endpoints, and each change of the modified energy has magnitude at most e, the measured energy can increase by at most 2d + Te. It imposes no closeness condition in the interior.

```text
For every H M as sequence
For every T as natural
For every d e as real
Assume abs(H(0) − M(0)) ≤ d
Assume abs(H(T) − M(T)) ≤ d
Assume belowIndex(k,T,abs(M(k + 1) − M(k)) ≤ e)
Show H(T) − H(0) ≤ 2 × d + asReal(T) × e
```

## Guide to the seven problems

### Modified-gradient dynamics

[Read 17 statements](engineering.cme#L1) · [Paper](https://arxiv.org/abs/2611.14756) · [Pinned proof source](https://github.com/magbenji/discrete-modified-gradient-lean/tree/5e25ee8c92fe392236c4831559f23b709af33e40)

An operator is continuous, linear and acts on E. The step bounds a,b mean symmetry, 0 ≤ a ≤ b and a‖x‖² ≤ ⟨Px,x⟩ ≤ b‖x‖² for every x. A gradient at z represents the Fréchet derivative by inner product. The local gradient hypothesis requires r > 0, L ≥ 0 and an L-Lipschitz gradient g of f throughout the closed ball of radius r around z.

An isolated maximum is strict on some punctured closed ball of positive radius. Isolated critical means g is nonzero on such a ball. The orbit updates x(k+1) = x(k) + P(k)g(x(k)) for every k ≥ n. In UniformStability, d must work for **all** start times n and trajectories. The growth assumption means convergence to positive infinity, stronger than an unbounded subsequence.

### System identification

[Read 7 statements](engineering.cme#L270) · [Paper](https://arxiv.org/abs/2611.18220) · [Pinned proof source](https://github.com/manasdm/Lean-SysID/tree/8e6dede4bf7f8b2377125f2d4c33f74d06ead779)

The scalar trajectory starts at x and multiplies by a each step. A signal is a real value at each integer time. A predictor takes a parameter and two signals u,y to a predicted signal. The ARX parameters are two coefficient vectors. The predictor subtracts the weighted sum of the previous n outputs from the weighted sum of the previous m inputs. Equality of predictors means equality for every input, output history and time.

Prediction loss is the sum of squared errors at times 1 through N divided by N, including the totalized case N = 0. Simulation starts at x and iterates x(t+1) = Ax(t) + Bu(t). The zero input is the whole zero signal.

### Weighted sampling

[Read 2 statements](engineering.cme#L317) · [Paper](https://arxiv.org/abs/2611.18455) · [Pinned proof source](https://github.com/inody/wmfki_lean/tree/e8efa5d0eb80854071adc5dd273af3d3e50cfa21)

The index set indices(T) contains 0 through T−1. Each X(i) is a real random variable on W with finite second moment and almost everywhere strong measurability under M. Independence is pairwise for distinct indices: for each i≠j and measurable Borel sets A,B the measure of X(i)⁻¹(A) ∩ X(j)⁻¹(B) equals the product of their measures (extended nonnegative masses). Square integrability is Mathlib MemLp at exponent 2. M is a measure with no explicit probability normalization hypothesis. Variance converts the nonnegative extended integral of the squared deviation from the ordinary Bochner integral mean to a real number, sending infinity to zero. There is no implicit division by the total measure. RefreshedVariance uses weights w(t)/P over pairs of time and sample indices. It permits T = 0 and requires P > 0.

### EV charging

[Read 3 statements](engineering.cme#L337) · [Paper](https://arxiv.org/abs/2611.10902) · [Pinned proof source](https://github.com/canberksaner/bic-public/tree/fb87e637089479698beee31fbc26654075441dcc)

The admissible rates are zero together with the closed interval [a,b(i)]. B is the total budget and l the nonnegative multiplier. Only Allocation explicitly requires feasibility of x. The general multiplier and budget-gap comparisons bound the reward of a feasible competitor y. They do not imply that x is feasible or establish an algorithm's runtime.

### Contextual search

[Read 1 statement](engineering.cme#L383) · [Paper](https://arxiv.org/abs/2611.09615) · [Pinned proof source](https://github.com/renatoppl/trace-square-root/tree/8b3d893ab6931d6f792d4deae2702fb567f545d6)

Average the two equally likely signs e = ±1. The posted price is m + re/2. Feedback Y is +1 when z is at least the price and −1 otherwise. The new center and scale are m + rY/(3−eY) and 3r/(3−eY). The potential is r + (m−z)²/r. The reading keeps the exact expected loss and both decrease bounds.

### Transition polynomials

[Read 13 statements](engineering.cme#L392) · [Paper](https://arxiv.org/abs/2605.14610) · [Pinned proof source](https://github.com/SZabolotnii/Ku-PATP-code-supplement/tree/69788a926f22aa1e493753200de85d302f3d9d11)

At index i and parameter a the exponent is 1/i + (4−i−3/i)a + (2i−4+2/i)a². The collision factor is 1 + (ij−3)a − (2ij−2)a². ExponentZero includes i = 0 under the division convention above.

The entropy coefficient is exp(H)/(2s). The Gaussian, uniform and Laplace entropy inputs are respectively ln(2π exp(1)s²)/2, ln(s) and ln(2s exp(1)). These are algebraic identities given the entropy formulas. The examples do not derive the formulas from densities.

### Alternating mirror descent

[Read 6 statements](engineering.cme#L459) · [Paper](https://arxiv.org/abs/2611.05243) · [Pinned proof source](https://github.com/CoffeeAndConvexity/AltOMD-Lean/tree/49ade84f42e7d4fd862a3bd48d6a0c039904849a)

Worst regret is the real supremum over comparators c of the sum of costs f(c,k) before T, using Lean's total real supremum. No topology on comparators is required. The binary order is the natural base-two logarithm rounded down, with value zero at zero. The step size is 1/(16a(binaryOrder(T)+2)). The real base-two logarithm also takes zero to zero. ScheduledRegret retains the per-step identity, endpoint constraints and defect bound. The analytic work establishing these assumptions for a given algorithm lies outside this reading.

## Reproduction

Use the repository's Lean and Mathlib 4.36.0 environment. The two compilers need only Lean and Python. The comparison also needs Mathlib and trusted upstream code. Inspect the pins before replaying external Lean files. No upstream build scripts are run.

```sh
python books/check.py --profile engineering --document books/engineering.cme
python books/test_engineering.py
lake exe cache get
lake env python books/engineering.py /tmp/engineering-sources --fetch
```

Omit --fetch to repeat offline. Add --paper 2611.10902 to check one project. The directory contains a Git repository named by each arXiv identifier. The loader reads the exact committed blobs even if local files change.

The [replay driver](engineering.py) supplies narrower imports and combines selected source files in dependency order in one temporary module per project. For contextual search it extracts only the sign, coin expectation and scalar update definitions from the larger definitions file. The selected proof bodies and statements remain intact. This checks them under a common toolchain. It does not rebuild each entire project in its original environment.

For each controlled text the Lean and Python compilers must produce identical expression text before the driver consults the proof sources. Lean's **CME.unique** proves that two successful readings of the same document under a fixed dictionary yield the same output string. It does not prove that English readers always understand the string the same way.

The driver extracts the proposition from the original proof term by passing it to a function returning its implicit proposition argument. With automatic implicit variables disabled, Lean proves equality of the compiled proposition and that type by reflexivity. This tests definitional equality, including reduction of local definitions. It cannot certify arbitrary logically equivalent rewrites. The driver checks axiom reports for both the proof and the comparison against the standard set of propositional extensionality, classical choice and quotient soundness.

Seven additional controls change one text each. They shift an inclusive time boundary, strengthen a multiplier constraint, remove a nonzero condition, reverse the sign of a log adjustment, alter a sample denominator, reduce a regret constant and change a potential bound. Each edited proposition must elaborate separately and the reflexivity check must fail. This tests sensitivity to those edits. It does not prove that the changed statements are false.

During development, a sum of successive differences initially lost the subtraction from its scope. The shared sum templates now parenthesize the complete summand. The telescope example exercises this case, and the comparison forbids Lean from silently inserting an extra free index.

## Recorded development replay

On Lean 4.36.0 with Mathlib 4.36.0, both compilers agreed on all 49 texts. All 49 original proofs replayed in the environments above. The kernel accepted 49 type comparisons by reflexivity and the axiom audit passed for the 98 declarations. All seven edited texts elaborated and failed the equality check as intended. The seven controls were designed alongside the implementation. This is a regression suite, with no held-out accuracy estimate or human readability measurement.
