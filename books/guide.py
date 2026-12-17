"""Reader-facing notes are commentary. They never supply arguments to the compiler."""
INTRO="""# Two papers in Constrained Math English

Read each displayed block as a complete mathematical statement using the vocabulary on this page. The notes explain notation and scope. Only the indented code panels are input to the compiler. You can compare each claim with the linked manuscript passage. Both papers were available when these translations were prepared.

## How to read a block

* **For every** introduces arbitrary objects. **Assume** restricts them. **Let** names a value. **There exists** asks for a witness that may depend on earlier variables. Each of these applies to everything that follows at that indentation level and deeper, until the indentation decreases.
* **Show** states a conclusion, never a proof step. All conclusions at one level must hold together. **Also** groups an indented subclaim. Returning to the previous level ends the local scope. For example, in C12 there is one rule satisfying three requirements. The next branch considers every admissible competitor, independently of that witness.
* **every(i,P)** and **someValue(i,P)** mean that P holds for every i or for at least one i. The application determines the index set. **forMembers(i,S,P)** restricts i to S. **map(x,E)** denotes the function taking x to E. **realMap** specifies a real input. **sequenceOf(n,E)** gives the nth term starting at zero. **tends** means convergence as n grows without bound. **eventually** means for all sufficiently large n.
* **sum** ranges over all indices of the named variable. **sumBefore(i,n,E)** adds E for 0 ≤ i < n and gives zero on an empty range. **belowIndex** uses that strict upper bound, **throughIndex** includes n. Natural subtraction stops at zero. **asReal** changes a count to a real number.
* Parentheses group expressions. Use the usual arithmetic order, then comparisons, negation, conjunction, inclusive disjunction, implication and finally equivalence. **iff** means if and only if. **when(P,a,b)** returns a if P holds and b otherwise. **ln** is natural logarithm. **leftClosed(a,b)** includes a and excludes b. **first** and **second** select components of an ordered pair.
* The formal real operations are total. Division by zero gives zero, the square root of a negative number gives zero and ln takes the absolute value away from zero, with ln(0) defined as zero. An ordinary derivative defaults to zero where it does not exist. **hasDerivative** requires existence. Check all endpoint assumptions before interpreting a formula by ordinary calculus.

## TINA definitions

A **team(I,K,A)** consists of a simple communication graph on agents I, a state owner for each coordinate in K, an acting agent for each action in A, a linear target map and a fixed positive definite quadratic weight matrix Q. W is the sample space with law P. A random vector on W indexed by K assigns a real value to each outcome and coordinate. A process X gives such a vector at each real time. An assignment from A to I is a function A → I. Decidable equality means equality can be tested on that set.

**observations(M,r,Y)** gives each agent the coordinates of snapshot Y owned within r hops, including itself. Radius may be infinite. **regret(M,P,r,Y,X)** is the infimum over measurable rules of the expected loss relative to the target at X. Each action uses its actor's observation and the induced joint action must be square integrable. **loss** is half the expected Q-weighted squared distance from the target. **baseline** is loss at zero action. **localLoss** uses a fresh radius-zero observation. **globalLoss** uses a complete snapshot. **omission** divides fresh regret at radius r by the baseline.

**stationaryPrediction(P,X,T,t,d)** requires T > 0 and delay d ≥ 0. At each time X is measurable and square integrable with identical one-time distributions. Given the entire old state X(t−d), the conditional mean of X(t) equals exp(−d/T) times that old state almost surely. No independence of successive states is required.

**aggregateTeam(M,q,g)** has n agents, each owning and controlling its own coordinate. Its weights are q times the identity plus g times the all-ones matrix. Its target map is the inverse weight matrix. **independentStates(P,X,s)** requires measurability, square integrability, independent centered coordinates and second moment s² for each. **indices(n)** runs from 0 to n−1. A **localRule** maps each local observation to the corresponding action. **admissible** means measurable coordinate rules and a square-integrable joint action. **joint** evaluates all these rules together. **almostEqual(P,u,v)** means equality outside a P-null set.

**smoothPair(e,f,D)** requires D > 0, continuously differentiable delay f and omission e on [0,D], restricted derivatives f′ ≥ 0 and e′ ≤ 0, and 0 ≤ e < 1 throughout. **gain(e,f,T)** sends r to (1−e(r)) exp(−2f(r)/T). On the positive baseline assumed earlier in the paper, maximizing gain minimizes regret. **maximizes(G,S,x)** compares G(x) with all values on S. The interval condition supplies feasibility in C15.

**canonicalGaussian(P,X,s,h,T)** is a jointly Gaussian field of mean zero, measurable at each position and time, continuous in position for every sample and time. Spatial length h and time constant T are positive. Covariance at spacetime separations u and v is s² exp(−|u|/h) exp(−|v|/T). **fieldLoss(P,q,X,l,r,d,z,t)** is the optimal half-q-weighted mean squared error for the spatial average at (z,t) with density exp(−|u|/l)/(2l), given the radius-r field snapshot at time t−d. **fieldOmission** divides the zero-delay loss by q/2 times target variance. **optimalRadius(l,h,v,T)** is the x defined in C19.

For the appendix, **information(I,W)** assigns a sigma-algebra of events to each agent. **subSigmaAlgebra** requires inclusion in the ambient sigma-algebra. **observedEvents** is the sigma-algebra generated by an observation. **policies(P,a,F1)** consists of square-integrable actions measurable coordinatewise with respect to the acting agent's information. **closedLinearSpace** means closed under zero, addition, scalar multiplication and mean-square limits up to almost-sure equality. **idealAction(Q,b)** is Q⁻¹b. **projection(P,Q,S,x,p)** means p belongs to S and x−p is orthogonal to every member of S under the inner product E[uᵀQv]. **normSquared** uses this inner product. **informationRegret** takes the loss infimum over these policies. **cost** averages uᵀQu/2 − bᵀu + c. **residualMeansZero** conditions each coordinate of Qu−b on its actor's information and requires zero almost surely. **blockEquations** equates each row of Q applied to own actions and conditional means of other agents' actions to the corresponding conditional mean of b, almost surely. **conditionalMean(P,x,Z)** conditions x on the common observation Z.
"""
MARKOV_TEXT="""## Markov definitions

A **binaryChain** has stationary probabilities p and q of zero and one, both positive with p+q=1. Transition probabilities a from zero to one and b from one to zero lie strictly between zero and one, with pa=qb. Persistence is 1−a−b. A = p(1−a), B = q(1−b) and C = pa. The pair law in order 00, 01, 10, 11 is (A,C,C,B). **crossMass** is C for each unequal pair separately. Outside the general binary-chain claims, p alone is the flip probability of a stationary symmetric chain with uniform starting bit.

**D** is allowed Hamming distortion per symbol. The budgets for pairs, triples and quadruples are 2D, 3D and 4D. Their rates are bits per block. **information** is mutual information in nats for the specified marginals and joint law. Divide by ln(2) for bits. **optimalChannel** requires a nonnegative joint law with both stated marginals, expected distance within budget and minimum mutual information among all such channels with that source, including all reproduction marginals. **jointLaw(P,Z,q,d,u)** has entries q(y)P(x)u^d(x,y)/Z(x), where the normalizer sums q(y)u^d(x,y) over y. A zero multiplier base uses 0^0=1. A tilted variance is the variance under the source of the block budget times log₂(u) minus log₂(Z). **pairwiseVariance(s,Z)** sums sᵢsⱼ log₂²(Zᵢ/Zⱼ) over i<j.

**uniqueSupport** requires a unique optimal reproduction marginal attaining exact distortion with positive entries precisely on the indicated words. **pairRate** gives the achieved minimum in bits. **achievesGibbs** requires the stated normalizer and a minimizing channel of the joint-law form above. **minimizesInformation** uses the pair budget. **pairPrior(A,B,C,u)** has numerators A−2Cu+Bu², C(1+u²)−(A+B)u twice, and B−2Cu+Au², all divided by (1−u)². **reducedPrior** instead puts (A−Bu²)/((A+B)(1−u²)) and (B−Au²)/((A+B)(1−u²)) on the constants. **reducedNormal** has entries A(1+u²)/(A+B), u, u, B(1+u²)/(A+B). **pairClassVariance** uses weights A,2C,B. A majority pair repeats a most probable bit. **entropyNats** and **binaryEntropy** are binary entropy in nats and bits respectively.

For triples, classify by 0, 1 or 2 changes. The source weights are (1−p)², 2p(1−p), p². **byChanges** assigns the three listed values to these classes. **classPrior** distributes the three supplied masses uniformly inside each class of sizes 2,4,2. **tripleMean** and **tripleVariance** use source class weights. **fullPrior** applies x ↦ (x−D(1−D))/(1−2D)² to (1−p)², p(1−p), p² and doubles the middle result before using classPrior. **sixPrior** uses masses 1−2b,2b,0 with b = (pH/(1+p)−c)/(a−c), H=(1+u)(1+u+u²)/2, a=(1+u³)/2 and c=(u+u²)/2. **middleCost** is p²+u/(1+u)+(1−p²)u(1+2u)/(1+u+u²). **constantCost** is (1−p)²·3u³/(1+u³) + (1−(1−p)²)(1+u/(1+u)). **flipVariance** is p(1−p)log₂²((1−p)/p).

For four symbols, group words by reversal and bit complement. The even group has four two-word classes of weights (1−p)³, p(1−p)², p²(1−p), p³. The odd group has two four-word classes of weights 2p(1−p)², 2p²(1−p). Within a group index from zero in this order. **simplex** is the set of six nonnegative masses summing to one. **slice(t)** fixes even mass t. **fourPrior** divides each class mass uniformly. **classNormal** gives each class's channel normalizer. **objective** is the sum of source class weights times ln of those normalizers. **ratios** divides each source weight by its normalizer. **fourVariance** is the variance of negative log₂ normalizers using source class weights.

| Class | Representative | Group | Words | Source mass |
| --- | --- | --- | ---: | --- |
| 0 | 0000 | even | 2 | (1−p)³ |
| 1 | 0011 | even | 2 | p(1−p)² |
| 2 | 0110 | even | 2 | p²(1−p) |
| 3 | 0101 | even | 2 | p³ |
| 4 | 0001 | odd | 4 | 2p(1−p)² |
| 5 | 0010 | odd | 4 | 2p²(1−p) |

**allocations** are functions of u and t returning six weights. **levels** are real-valued functions of u and t. **prefixRatio(S,m,c,h)** is the sum of the first h weights divided by m+hc. **clipped(S,r,c)** assigns max(0,S(i)/r−c). **positiveCount** counts positive entries among the first N. **joinGroups** concatenates both groups. **paritySlope** is the even level minus the odd level plus (u²−(u+u³)/2) times the even minus odd totals of the ratios. **baseTerm** is u² times mass of the same group plus (u+u³)/2 times the opposite mass. **factor** is ((1+u⁴)/2−u²) divided by half the class size. Their derivative names hold weights fixed. For any six values w, **classNormal(u,w,i)** is baseTerm(u,w,i) + factor(u,i)·w(i). This linear formula also applies to the unnormalized ratios in the threshold test. **derivativeWithin(F,g,S,t)** states that F has derivative g at t along S. On the closed unit interval that includes one-sided derivatives at both ends. **graphOfOptima** pairs 0<u<1 with every simplex maximizer of the objective. **approachedByActive** and **approachedByInactive** require membership in the closure of the graph portions with the specified mass positive and zero, respectively.

In **Recurrence**, a length-k reproduction law is backward feasible if passing its bits through independent binary symmetric channels with flip probability D gives the source law. **inverseNonnegative** checks every entry of the algebraically inverted law at z=1−2D. **maximumMoment** is the greatest absolute conditional next-spin mean over positive-mass reproduction prefixes of length n under that inverse law. **grayThreshold(p)** is (1−2√r/(1+r))/2 with r=1−2p. For a given prefix y, multiply the bitwise factors (1+spin(xᵢ)spin(yᵢ)/z)/2 over the source prefix x. The expectation is the inverse mass. Weight the same product by the next source spin before taking expectation and divide by that mass to obtain the moment. Zero has spin −1, one has spin +1.

In **FiniteBlockVarentropy**, initial surprise is minus log₂ of the starting mass. **edgeSum** adds minus log₂ of each transition probability. **edgeCovariance** concerns successive transition surprises and **initialCovariance** the initial and first transition surprises. **blockVariance** is the variance of total surprise. **backwardPoint** requires 0 ≤ D below the smaller stationary mass and a reproduction probability law passed backward as above. **boundedOrder** means big O as n tends to infinity.

In the limit claims, index n represents a word of length n+1. **wordWeights(n)** assigns a real weight to each such word. A **family** assigns such a function for every n. **sourceLaw** is the stationary symmetric path law. **adjacentLaw** retains the transition across the cut. **jointDistance** adds the two Hamming distances. **score(t,d,q)** sends x to −ln of the sum over y of q(y) exp(−t d(x,y)). **optimalPrior** is a probability law minimizing mean score. **independentScores** means that expectations of products of arbitrary real test functions of the two scores factor under the adjacent law. **deviation** divides the score standard deviation in nats by √(n+1).

**blockRate** is the Hamming-constrained rate in bits per symbol. **rate** is its limiting value. **bestSlope** is a nonnegative multiplier maximizing minimum mean score per symbol minus multiplier times D. **operationalRate** is log₂ of the smallest codebook size meeting excess-distortion probability at most e, divided by length. **upperQuantile(e)** is the standard normal upper-tail quantile.
"""

NOTES = {
'C07':('Combining spatial limits and delay','X(t−d) is the stale snapshot. X(t) is the state being tracked. The second term uses a fresh snapshot at the same radius.'),
'C07b':('The normalized identity','Divide by the baseline only in the positive case.'),
'C08':('The cost of a stale complete snapshot','Every agent has access to the full earlier state.'),
'C10':('When fresh local information wins','L is the local loss and G the stale global loss. The formal equality case is stated in both directions. The paper also explicitly mentions the lower bound on e.'),
'C12':('The optimal local policy with aggregate coupling','The first branch asserts pointwise attainment. The next asserts almost-sure uniqueness of the induced output. The three numerical identities hold outside both branches.'),
'C15':('Balancing two marginal effects','The optimizer is interior. The locked smoothness assumption does not require zero delay at zero, unlike the section setup.'),
'C16':('Optimal radius with an exponential omission curve','a is initial omission, l a length, v speed and T the time constant. The cap may be zero.'),
'C18':('Spatial omission in a Gaussian field','h is the spatial correlation length and l the length of the decision kernel.'),
'C19':('Optimal radius for a synchronized snapshot','Delay grows as r/v. The last line identifies exactly when a positive radius is worthwhile.'),
'C19b':('How the radius changes','In the positive-radius regime vary one of T, v, h and l at a time, holding the other three fixed.'),
'C01':('Projection onto the admissible policies','The first branch uses a probability law. The separate graph identity only needs a measure and places no finiteness restriction on the agent set.'),
'C02':('Coupled conditional equations','Each action uses the information of its actor. Optimality here includes uniqueness up to almost-sure equality.'),
'C03':('Common observation','Every actor observes the same Z. The conditional mean is of the entire ideal action.'),
'FirstChange':('First loss of support','The three branches cover positive, negative and zero persistence. With negative persistence and equal stationary masses, neither constant remains at the threshold.'),
'PersistentPair':('Pair rates and variances','Both first and second formulas are required at D=r in the formal target. The paper starts its second branch strictly above r. This is a stronger endpoint requirement to review.'),
'ThreeSymbol':('Three-symbol transitions','The first transition d belongs to the six-word support. The second h belongs to the two-word support. Each branch uses the same channel for its rate and variance.'),
'ThreeDisplay':('Three-class variance identity','The display also applies to arbitrary strictly positive class normalizers.'),
'FourSymbol':('Four-symbol allocation and rates','Choose w,e,o once for all u,t. Choose h afresh inside each parity group. In the distortion branch choose u and t for each D. The last branch treats both entry and exit.'),
'FourDisplay':('Six-class variance identity','w may be any probability vector on the six classes.'),
'Recurrence':('When a backward channel exists','H(n) is the paper’s H with index n+1. H may depend on D, whereas d works for every D. The recurrence needs every preceding strict test including n itself. Equality is allowed at the last feasibility test.'),
'FiniteBlockVarentropy':('Variance of block surprise','n counts transitions. A path contains n+1 bits. Its first component is the first bit and its second is the remaining path.'),
'OneCut':('Separating two adjacent scores','The two pieces have lengths i+1 and j+1. They share a transition in their joint law. The independence claim concerns scores, not words.'),
'VarianceLimit':('A common limit over block lengths','One continuous curve f works at every multiplier. At differentiability points the normalized variance limit is required for every choice of maximizing multipliers and optimal priors.'),
'QuantitativePositivity':('A strictly positive lower bound','The witness W is common to all families of optimal priors.'),
'LowDistortionConverse':('A one-sided operational bound','Every strictly smaller a is eventually beaten. This expresses a lower limit, even if the sequence is unbounded.'),
'DispersionConjecture':('Operational dispersion — OPEN CONJECTURE','A proposed reading only. V is chosen before the error tolerance e and must work for every e. The last line multiplies the rate gap by the square root of the path length, moving the little-o remainder into a convergence claim. No pre-existing target or proof is available.'),
}

def render():
    from check import docs, key, ROOT
    import json
    from inventory import TINA,MARKOV
    manifest=json.loads((ROOT/'papers/manifest.json').read_text())
    sections={key(t['name']):r for r in manifest.values() for t in r['targets']}
    sections['DispersionConjecture']=manifest['conj:hier']
    parts=[]
    for paper,guide,pin in [('tina',INTRO,TINA),('markov',MARKOV_TEXT,MARKOV)]:
        parts.append(guide.strip())
        for k,text in docs(paper).items():
            row=sections[k]
            url=f"https://github.com/ANRGUSC/{row['paper']}/blob/{pin}/{row['source']}#L{row['line']}"
            title,note=NOTES[k]
            parts.extend([f'### {title}',f'[{k} · original passage]({url})',note])
            if k=='ThreeSymbol':
                parts.append("""| Distortion | Support | Normalizer regime |
| --- | --- | --- |
| 0 ≤ D < d | 8 | full |
| d ≤ D < h | 6 | full at d, then middle |
| h ≤ D < 1/2 | 2 | constant words |""")
            if k=='FourSymbol':
                parts.append('Read in four stages. Allocate the two group masses, optimize their split, match the distortion budget, then test the support boundary.')
            parts.append('```text\n'+text+'\n```')
    return '\n\n'.join(parts)+'\n'

if __name__=='__main__':
    from pathlib import Path
    Path(__file__).with_name('READ.md').write_text(render())
