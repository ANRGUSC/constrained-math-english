integer ℤ
rational ℚ
complex ℂ
extendedNonnegative ℝ≥0∞
truth Prop
boolean Bool
asComplex ($1 : ℂ)
toReal ENNReal.toReal
asExtended ENNReal.ofReal
finiteSubsets Finset
cardinality Finset.card
allElements Finset.univ
select Finset.filter ($2) (Finset.univ : Finset ($1))
insertElement insert
union ($1) ∪ ($2)
intersection ($1) ∩ ($2)
subset ($1) ⊆ ($2)
unionOver Finset.biUnion ($1) (fun $2 => $3)
sumIn ∑ $1 ∈ ($2), ($3)
product ∏ $1, ($2)
productIn ∏ $1 ∈ ($2), ($3)
allOf ∀ $1 : $2, $3
someOf ∃ $1 : $2, $3
memberExists ∃ $1 ∈ $2, $3
compose ($1) ∘ ($2)
graph SimpleGraph
adjacent ($1).Adj ($2) ($3)
contact Paper.Covey.Contacts
submodular Stoc.Submodular
diminishingReturns Stoc.DiminishingReturns
independencePolyhedron Stoc.indepPoly
tightSet Stoc.IsTight
finiteLaw WeightedMatching.FiniteLaw
expected WeightedMatching.expectation
eventProbability WeightedMatching.probability
finiteDistribution TransparencyLean.FiniteDist
mean TransparencyLean.FiniteDist.expect
pointMass TransparencyLean.FiniteDist.pointMass
polynomials Polynomial
monic Polynomial.Monic
degree Polynomial.natDegree
evaluateIn Polynomial.aeval ($2) ($1)
extensionFamily (∀ $1 : $2, $3)
atType ($1) ($2)
coordinatePolynomial ExplicitRIP.NormForm.coordinatePolynomial
@field K	{vK : Type u} [Field vK]
@field K and finite index type I	(vK : Type u) [Field vK] (vI : Type v) [Fintype vI]
@family E of extension fields of K indexed by I	(vE : vI → Type w) [∀ i, Field (vE i)] [∀ i, Algebra vK (vE i)]
@decidable equality on W	[DecidableEq vW]
probabilityMeasures MeasureTheory.ProbabilityMeasure
mixture Blotto.mixtureMeasure
totalMass ($1) Set.univ
asMeasure (($1) : MeasureTheory.Measure _)
almostEvery ∀ᵐ $1 ∂($2), $3
normSquare Complex.normSq
choose Nat.choose
factorial Nat.factorial
seriesMagnitude SkiRental.Scalar.lemma20VMag
partialSeries SkiRental.Scalar.UPartial
nonincreasing Antitone
matrixTranspose Matrix.transpose
matrixMultiply ($1) * ($2)
dotProduct dotProduct
smoothAt ContDiffAt ℝ ($1) ($2) ($3)
nthDerivative iteratedDeriv
orderedPartitions OrderedFinpartition
partCount ($1).length
partSize ($1).partSize ($2)
hyperbolicTangent Real.tanh
coprime Nat.Coprime
pairwise Pairwise
congruent Nat.ModEq ($3) ($1) ($2)
@as finite type	{$1 : Type u} [Fintype $1]
@as finite small type	{$1 : Type} [Fintype $1]
@as finite small type with decidable equality	{$1 : Type} [Fintype $1] [DecidableEq $1]
@as field	{$1 : Type u} [Field $1]
@as measurable type	{$1 : Type u} [MeasurableSpace $1]
@as type	{$1 : Type u}
@as type with decidable equality	{$1 : Type u} [DecidableEq $1]
@as second type	{$1 : Type v}
@as second finite type	{$1 : Type v} [Fintype $1]
@as third finite type	{$1 : Type w} [Fintype $1]
posteriorScheme TransparencyLean.PosteriorScheme
signalWeights ($1).weights
posterior ($1).posterior ($2)
@finite outcome and signal types W I	{vW : Type u} {vI : Type v} [Fintype vW] [Fintype vI]
reciprocal ($1)⁻¹
@as finite type with decidable equality	{$1 : Type u} [Fintype $1] [DecidableEq $1]
@decision procedure for adjacency on G	[DecidableRel vG.Adj]
@as second and third finite types	{$1 : Type v} {$2 : Type w} [Fintype $1] [Fintype $2]
