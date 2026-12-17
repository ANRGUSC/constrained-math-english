euclidean EuclideanSpace ℝ (Fin ($1))
realInner @inner ℝ _ _ ($1) ($2)
hyperplaneProjection Papers.arxiv_2505_09061.FedKaczmarz.orthHyperplaneProj
cos Real.cos
compacton Papers.arxiv_2508_18994.compactonK22
realDiagonal Papers.arxiv_2505_00791.realDiag
hermitian Matrix.IsHermitian
@as decidable finite type	{$1 : Type u} [DecidableEq $1] [Fintype $1]
binaryValue Papers.arxiv_2508_03987.natOfBits
booleanNot (!$1)
continuous Continuous
mtlFormula Papers.arxiv_2509_10146.Formula
nonemptyRationalIntervals NonemptyInterval ℚ
mtlAlwaysFuture Papers.arxiv_2509_10146.Formula.boxPlus
mtlEventuallyFuture Papers.arxiv_2509_10146.Formula.diamondPlus
mtlNegation Papers.arxiv_2509_10146.Formula.neg
mtlEquivalent Papers.arxiv_2509_10146.Formula.Equiv
lists List
append ($1) ++ ($2)
orderedSubword List.SublistForall₂ (· ≤ ·) ($1) ($2)
@as preordered type	{$1 : Type u} [Preorder $1]
thueMorse Papers.arxiv_2507_23659.thueMorse
thueMorseMorphism Papers.arxiv_2507_23659.tau
wordLength List.length
orientation Papers.arxiv_2510_09417.orient
cycleDistance Papers.arxiv_2512_00506.cycleDist
rieszEnergy Papers.arxiv_2502_01163.rieszEnergy
@as pseudometric type	{$1 : Type u} [PseudoMetricSpace $1]
@as second pseudometric type	{$1 : Type v} [PseudoMetricSpace $1]
mahalanobisDepth Papers.arxiv_2511_19375.mahalanobisDepth1D
matrixOfType Matrix ($1) ($2) ($3)
activeMask Papers.arxiv_2508_01418.activeParamSet
rightClosed Set.Ioc
firNorm Papers.arxiv_2501_10166.filterNorm
positiveDefinite Matrix.PosDef
symmetricMatrix Matrix.IsSymm
noiseCorrelation Papers.arxiv_2507_12313.dichotomousAutocorr
iterate Nat.iterate ($1) ($2) ($3)
greatestElement IsGreatest
setOf {$1 : $2 | $3}
divides ($1) ∣ ($2)
multiplicity multiplicity
@as group	{$1 : Type u} [Group $1]
subgroups Subgroup
leftCosets ($1) ⧸ ($2)
leftSummand Sum.inl
rightSummand Sum.inr
cosetIntersectionGraph Papers.arxiv_2511_22750.cosetIntersectionGraph
nonemptySet Set.Nonempty
cosetSet Quotient.out ($3) • (($2) : Set ($1))
@as group and action space	{$1 : Type u} {$2 : Type v} [Group $1] [MulAction $1 $2]
stabilizer MulAction.stabilizer
conjugateSubgroup Papers.arxiv_2503_14511.conjSubgroup (($1)⁻¹) ($2)
subgroupGeneratedBy Subgroup.closure
wholeSubgroup (⊤ : Subgroup ($1))
connectedGraph SimpleGraph.Connected
cayleyGraph Papers.arxiv_2502_19372.cayleyGraph
@as second field	($1 : Type v) [Field $1]
@as countable type	($1 : Type u) [Countable $1]
countable Countable
freeAlgebra FreeAlgebra
primeSubfield (⊥ : Subfield ($1))
@as second index sort	{$1 : Sort v}
openSubsets TopologicalSpace.Opens
infimumOf ⨅ $1, $2
openInterior TopologicalSpace.Opens.interior
indexedIntersection ⋂ $1, $2
underlyingSet (($1) : Set ($2))
continuousFunctions ContinuousMap
supremum sSup
image ($1) '' ($2)
universalSet Set.univ
finiteGraphPath Papers.arxiv_2512_15975.IsKappaPath
reversedIndex Fin.rev
rectangularLattice Papers.arxiv_2512_07839.rectLattice
halfspaceVolume Papers.arxiv_2511_22393.halfspaceVolume
negatedSet - ($1)
@as real inner product space	{$1 : Type u} [NormedAddCommGroup $1] [InnerProductSpace ℝ $1]
determinant Matrix.det
gramMatrix Matrix.gram
initialTuple Fin.init
lastIndex Fin.last
distanceToSet Metric.infDist
linearSpan Submodule.span
range Set.range
uncurry Function.uncurry
typedMap fun $1 : $2 => $3
ridgeParameters Papers.arxiv_2508_17410.ParamSpace
ridgeAtom Papers.arxiv_2508_17410.ridgeAtom
@as integral domain	{$1 : Type u} [CommRing $1] [IsDomain $1]
characteristic ringChar
rootMultiplicity Polynomial.rootMultiplicity ($2) ($1)
polynomialSupport Polynomial.support
realPart Complex.re
complexLog Complex.log
complexExponential Complex.exp
@as real module	{$1 : Type u} [AddCommGroup $1] [Module ℝ $1]
backwardDifference Papers.arxiv_2501_15680.backDiff
naturalFinInterval (Finset.Icc ($1 : ℕ) ($2))
discountedPathSum Papers.arxiv_2503_12775.ProbabilityTheory.arwPathSum
diagonalBinarySequence Papers.arxiv_2510_15321.cantorBinaryDiag
functionRange Set.range
@measurable probability space W with law P	{vW : Type u} [MeasurableSpace vW] {vP : MeasureTheory.Measure vW} [MeasureTheory.IsProbabilityMeasure vP]
measurableAlmostEverywhere AEMeasurable
integrable MeasureTheory.Integrable
trigonometricEnvelope Papers.arxiv_2510_24080.quadEnvelope
nondecreasingOn MonotoneOn
boundedSet Bornology.IsBounded
quadraticFlux Papers.arxiv_2511_00672.quadraticFluxVector
finiteHalfOpen Finset.Ico
bilateralFormulas Papers.arxiv_2505_01593.Formula
formulaDual Papers.arxiv_2505_01593.Formula.dual
iterateMap Nat.iterate
orientations Papers.arxiv_2505_17289.EdgeOrientation
graphEdges ($1).edgeSet
unorderedEdge (($1) : Sym2 _)
sourceVertex Papers.arxiv_2505_17289.EdgeOrientation.src
destinationVertex Papers.arxiv_2505_17289.EdgeOrientation.dst
