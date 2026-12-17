binaryChain BinaryModel
persistence ($1).persistence
zeroMass ($1).p
oneMass ($1).q
mass00 ($1).A
mass11 ($1).B
crossMass ($1).C
pairLaw ($1).source
uniqueSupport SupportAt
always True
zeroPair (false,false)
onePair (true,true)
pairRate RateAt
logTwo logTwo
average mean
entropyNats binaryEntropyNats
variance variance
achievesGibbs GibbsPoint
pairPrior PairChannel.prior
reducedPrior ReducedPair.prior
reducedNormal ReducedPair.Z
pairVariance tiltedVariance
pairClassVariance ReducedPair.classVariance
minimizesInformation MinimizesAt
majorityPair majorityWord
pointMass pointMass
expectedDistance PairChannel.jointCost
information Channel.info
fullPrior fullPrior
sixPrior sixPrior
classPrior prior
tripleLaw markov
changes flips
activeCount supportSize
byChanges classValue
tripleMean classMean
tripleVariance classVariance
tripleTilt tilted
binaryEntropy binaryEntropy
flipVariance nu
middleCost middleCost
constantCost constantCost
tripleNormal normalizer
tripleDistance hamming
jointLaw FiniteRD.joint
optimalChannel FiniteRD.Optimal
channelCost Channel.cost (fun x y => ($1 x y : ℝ)) ($2)
threeValues (Fin 3 → ℝ)
threeWeights BlockHierarchy.PairVariance.threeWeights
pairwiseVariance pairSum
tiltThree Three.tilted
threeLevels Three.classValue
evenWeights evenS
oddWeights oddS
allocations (ℝ → ℝ → Class → ℝ)
levels (ℝ → ℝ → ℝ)
classWeights (Class → ℝ)
classes Class
simplex (stdSimplex ℝ Class)
slice paritySlice
evenTotal evenMass
oddTotal oddMass
objective objective
paritySlope paritySlope
ratios ratio
classNormal Z
baseTerm baseline
factor coefficient
baseDerivative baselineD
factorDerivative coefficientD
fourLaw source
fourPrior prior
fourDistance distance
classMass sourceClasses
classOf orbit
fourVariance classTiltVariance
prefixRatio WaterFilling.ratio
clipped WaterFilling.clipped
joinGroups join
positiveCount ((Finset.range ($1)).filter (fun i => 0 < ($2) i)).card
derivativeWithin HasDerivWithinAt
graphOfOptima {t : ℝ × (Class → ℝ) | t.1 ∈ Set.Ioo 0 1 ∧ t.2 ∈ stdSimplex ℝ Class ∧ IsMaxOn (objective ($1) t.1) (stdSimplex ℝ Class) t.2}
approachedByInactive ($1) ∈ closure {x | x ∈ ($2) ∧ x.2 ($3) = 0}
approachedByActive ($1) ∈ closure {x | x ∈ ($2) ∧ 0 < x.2 ($3)}
weightAt ($1).2 ($2)
fourSource Four.source
fourMasses Four.sourceClasses
fourNormal Four.Z
fourOrbit Four.orbit
fourWeights (Four.Class → ℝ)
maximumMoment MaximumAt
backwardFeasible BackwardFeasible
inverseNonnegative InverseNonnegative
grayThreshold BlockHierarchy.Recurrence.grayD
nonincreasing Antitone
paths Bits
pathLaw pathLaw
initialSurprise B
edgeSum edgeSum
blockVariance blockVariance
initialVariance varB
edgeVariance edgeVar
edgeCovariance gamma
initialCovariance kappa
backwardPoint BackwardPoint
tiltedVariance tiltedVariance
boundedOrder ($1) =O[Filter.atTop] ($2)
wordWeights Word ($1) → ℝ
jointWeights Word ($1) × Word ($2) → ℝ
family ((n : ℕ) → Word n → ℝ)
sourceLaw mass
adjacentLaw adjacent
distance distance
jointDistance jointDistance
optimalPrior Optimal
score score
independentScores IndependentScores
deviation omegaAt
canonicalCost canonicalCost
bestSlope MaximizingSlope
blockRate constrainedRate
rate BlockHierarchy.VarianceLimit.rateBits
operationalRate Converse.operationalRate
upperQuantile Converse.upperQuantile
threshold Recurrence.grayD
tripleWord Three.Word
fourWord Four.Word
wordMap ($1 → ℝ)
atValue ($1) ($2)
pairWeights (PairChannel.Word → ℝ)
pairJoint (PairChannel.Word → PairChannel.Word → ℝ)
tripleWeights (Three.Word → ℝ)
tripleJoint (Three.Word → Three.Word → ℝ)
pathWeights (Bits ($1) → ℝ)
