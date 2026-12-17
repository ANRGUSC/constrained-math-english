@real inner product space E	{vE : Type u} [NormedAddCommGroup vE] [InnerProductSpace ℝ vE]
@finite dimensional structure on E	[FiniteDimensional ℝ vE]
@topological space X	{vX : Type u} [TopologicalSpace vX]
@finite index set I	{vI : Type u} [Fintype vI]
@parameter set D	{vD : Type}
@comparator set C	{vC : Type u}
@nonempty comparator set C	{vC : Type u} [Nonempty vC]
@measurable space W with measure M	{vW : Type u} [MeasurableSpace vW] {vM : MeasureTheory.Measure vW}
@measurable space W with measure M and finite index set I	{vW : Type u} {vI : Type v} [MeasurableSpace vW] {vM : MeasureTheory.Measure vW} [Fintype vI]
functions ($1) → ($2)
subsets Set
indices Fin
pairs ($1) × ($2)
matrix Matrix (Fin ($1)) (Fin ($2)) ℝ
multiplyVector Matrix.mulVec
norm ‖($1)‖
innerProduct inner ℝ ($1) ($2)
scale ($1) • ($2)
distance dist
closedBall Metric.closedBall
compact IsCompact
openSet IsOpen
closure closure
boundary frontier
operator ($1) →L[ℝ] ($1)
stepBounds DiscreteStability.StepBound
gradientAt HasFDerivAt ($1) (innerSL ℝ ($2)) ($3)
localGradient DiscreteStability.LocalHyp
isolatedMaximum DiscreteStability.IsolatedMax
isolatedCritical DiscreteStability.IsolatedCrit
orbit DiscreteStability.IsOrbit
growsUnboundedly Filter.Tendsto ($1) Filter.atTop Filter.atTop
sumOver ∑ $1 : $2, ($3)
squareIntegrable MeasureTheory.MemLp ($1) 2 ($2)
pairwiseIndependent Pairwise (fun i j => ProbabilityTheory.IndepFun (($1) i) (($1) j) ($2))
variance ProbabilityTheory.variance
trajectory Tutorial.traj
signal SysId.Signal
predictors SysId.ModelStructure
predictionLoss SysId.VN
simulate SysId.simulate
arx SysId.arx
parameters SysId.ARXParams
admissible BIC.admissible
exponent PATP.piAlpha
collisionFactor PATP.exponentCollisionFactor
entropyCoefficient PATP.entropyCoefficient
gaussianEntropy PATP.gaussianEntropy
uniformEntropy PATP.uniformEntropy
laplaceEntropy PATP.laplaceEntropy
pi Real.pi
worstRegret AltOMD.totalRegret
stepSize AltOMD.stepSize
binaryOrder Nat.log 2 ($1)
logTwo Real.logb 2 ($1)
coinAverage TraceSqrt.rademacherExpect
potential TraceSqrt.scalarPotential
postedPrice TraceSqrt.scalarPostedPrice
newCenter TraceSqrt.scalarUpdatedCenter
newScale TraceSqrt.scalarUpdatedScale
