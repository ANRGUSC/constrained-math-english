@probability space W with law P	{vW : Type} [vF : MeasurableSpace vW] (vP : Measure vW) [IsProbabilityMeasure vP]
@probability law P on W	(vP : Measure vW) [IsProbabilityMeasure vP]
measure Measure
team Model
indices Fin
radius ℕ∞
process ℝ → $1 → $2 → ℝ
field ℝ → ℝ → $1 → ℝ
randomVector $1 → $2 → ℝ
randomVariable $1 → ℝ
assignment $1 → $2
information $1 → MeasurableSpace $2
matrix Matrix $1 $1 ℝ
positiveDefinite ($1).PosDef
subSigmaAlgebra ($1) ≤ vF
measurable Measurable
squareIntegrable MemLp ($1) 2 ($2)
integrable Integrable
idealAction fun ω => ($1)⁻¹ *ᵥ ($2) ω
policies policySpace
observedEvents MeasurableSpace.comap ($1) inferInstance
conditionalMean ($1)[$2 | MeasurableSpace.comap ($3) inferInstance]
almostEqual ($2) =ᵐ[$1] ($3)
closedLinearSpace IsClosedSubspace
projection IsQProjection
cost expectedCost
informationRegret sigmaRegret
normSquared qNormSq
residualMeansZero NormalEquations
blockEquations BlockNormalEquations
weights ($1).Q
actor ($1).actor
target ($1).target ($2)
observations ($1).obs ($2) ($3)
regret ($1).R ($2) ($3) ($4) ($5)
localLoss ($1).Rloc ($2) ($3)
globalLoss ($1).Rglob ($2) ($3) ($4)
baseline ($1).Rinf ($2) ($3)
omission ($1).etaS ($2) ($3) ($4)
stationaryPrediction TemporalAssumption
aggregateTeam IsAggregateModel
independentStates AggregateState
localRule Rule ($1).actor (fun i => ($1).Scope 0 i → ℝ)
admissible Admissible
joint jointAction
loss excessCost
smoothPair SmoothCurves
gain gain
canonicalGaussian CanonicalField
fieldOmission lineEtaS
fieldLoss lineR
optimalRadius canonRadius
atAgent ($1) ($2)
@finite sets I of agents, K of state coordinates and A of actions and measurable space W	{vI vK vA vW : Type} [Fintype vI] [Fintype vK] [Fintype vA] [MeasurableSpace vW]
@agent set I and finite sets K of states and A of actions and measurable space W	{vI vK vA vW : Type} [Fintype vK] [Fintype vA] [MeasurableSpace vW]
@agent set I and finite action set A with decidable action equality, plus probability space W with law P	{vI vA vW : Type} [Fintype vA] [DecidableEq vA] [vF : MeasurableSpace vW] (vP : Measure vW) [IsProbabilityMeasure vP]
@agent set I and finite action set A with decidable equality on both, plus probability space W with law P	{vI vA vW : Type} [Fintype vA] [DecidableEq vA] [DecidableEq vI] [vF : MeasurableSpace vW] (vP : Measure vW) [IsProbabilityMeasure vP]
@agent set I and finite action set A with decidable action equality, plus measurable spaces W and O	{vI vA vW vO : Type} [Fintype vA] [DecidableEq vA] [MeasurableSpace vW] [MeasurableSpace vO]
