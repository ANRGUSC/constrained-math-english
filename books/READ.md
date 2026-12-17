# Two papers in Constrained Math English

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

### Combining spatial limits and delay

[C07 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L379)

X(t−d) is the stale snapshot. X(t) is the state being tracked. The second term uses a fresh snapshot at the same radius.

```text
For every finite sets I of agents, K of state coordinates and A of actions and measurable space W
For every M as team(I,K,A)
For every probability law P on W
For every X as process(W,K)
For every T t d as real
For every r as radius
Assume stationaryPrediction(P,X,T,t,d)
Let a = exp(-d/T)
Show regret(M,P,r,X(t-d),X(t)) = (1-a^2)*baseline(M,P,X(t)) + a^2*regret(M,P,r,X(t),X(t))
```

### The normalized identity

[C07b · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L379)

Divide by the baseline only in the positive case.

```text
For every finite sets I of agents, K of state coordinates and A of actions and measurable space W
For every M as team(I,K,A)
For every probability law P on W
For every X as process(W,K)
For every T t d as real
For every r as radius
Assume stationaryPrediction(P,X,T,t,d)
Let B = baseline(M,P,X(t))
Assume 0 < B
Show 1 - regret(M,P,r,X(t-d),X(t))/B = exp(-2*d/T)*(1-omission(M,P,r,X(t)))
```

### The cost of a stale complete snapshot

[C08 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L453)

Every agent has access to the full earlier state.

```text
For every finite sets I of agents, K of state coordinates and A of actions and measurable space W
For every M as team(I,K,A)
For every probability law P on W
For every X as process(W,K)
For every T t d as real
Assume stationaryPrediction(P,X,T,t,d)
Show globalLoss(M,P,X(t-d),X(t)) = (1-exp(-2*d/T))*baseline(M,P,X(t))
```

### When fresh local information wins

[C10 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L497)

L is the local loss and G the stale global loss. The formal equality case is stated in both directions. The paper also explicitly mentions the lower bound on e.

```text
For every finite sets I of agents, K of state coordinates and A of actions and measurable space W
For every M as team(I,K,A)
For every probability law P on W
For every X as process(W,K)
For every T t d as real
Assume stationaryPrediction(P,X,T,t,d)
Assume 0 < baseline(M,P,X(t))
Let e = omission(M,P,0,X(t))
Let L = localLoss(M,P,X(t))
Let G = globalLoss(M,P,X(t-d),X(t))
Also
  Assume e < 1
  Let b = 1/2 * ln(1/(1-e))
  Show L < G iff b < d/T
  Show d/T = b iff L = G
Also
  Assume e = 1
  Show not (L < G)
```

### The optimal local policy with aggregate coupling

[C12 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L577)

The first branch asserts pointwise attainment. The next asserts almost-sure uniqueness of the induced output. The three numerical identities hold outside both branches.

```text
For every n as natural
For every q g s as real
Assume 2 ≤ n
Assume 0 < q
Assume 0 ≤ g
Assume 0 < s
For every M as team(indices(n),indices(n),indices(n))
Assume aggregateTeam(M,q,g)
For every probability space W with law P
For every X as randomVector(W,indices(n))
Assume independentStates(P,X,s)
Let Z = observations(M,0,X)
Let L = localLoss(M,P,X)
Also
  Also
    There exists f as localRule(M)
    Show admissible(P,Z,f)
    Also
      For every w as W
      For every i as indices(n)
      Show joint(f,Z,w,i) = X(w,i)/(q+g)
    Show loss(P,weights(M),target(M,X),joint(f,Z)) = L
  Also
    For every f as localRule(M)
    Assume admissible(P,Z,f)
    Assume loss(P,weights(M),target(M,X),joint(f,Z)) ≤ L
    Show almostEqual(P,joint(f,Z),map(w,map(i,X(w,i)/(q+g))))
Let N = asReal(n)
Show baseline(M,P,X) = N*s^2*(q+g*(N-1))/(2*q*(q+g*N))
Show L = N*s^2*g^2*(N-1)/(2*q*(q+g)*(q+g*N))
Show omission(M,P,0,X) = g^2*(N-1)/((q+g)*(q+g*(N-1)))
```

### Balancing two marginal effects

[C15 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L733)

The optimizer is interior. The locked smoothness assumption does not require zero delay at zero, unlike the section setup.

```text
For every e f as curve
For every T D as real
Assume 0 < T
Assume smoothPair(e,f,D)
For every x in openInterval(0,D)
Assume maximizes(gain(e,f,T),closedInterval(0,D),x)
Show derivative(map(r,ln(1-e(r))),x) = 2*derivative(f,x)/T
```

### Optimal radius with an exponential omission curve

[C16 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L773)

a is initial omission, l a length, v speed and T the time constant. The cap may be zero.

```text
For every a l v T as real
Assume 0 < a
Assume a < 1
Assume 0 < l
Assume 0 < v
Assume 0 < T
Let G = realMap(r,(1-a*exp(-2*r/l))*exp(-2*(r/v)/T))
Let x = l/2*max(ln(a*(1+v*T/l)),0)
Also
  For every r as real
  Assume 0 ≤ r
  Assume r ≠ x
  Show G(r) < G(x)
Show 0 < x iff 1 < a*(1+v*T/l)
Also
  For every D as real
  Assume 0 ≤ D
  For every r in closedInterval(0,D)
  Assume r ≠ min(D,x)
  Show G(r) < G(min(D,x))
```

### Spatial omission in a Gaussian field

[C18 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L872)

h is the spatial correlation length and l the length of the decision kernel.

```text
For every probability space W with law P
For every X as field(W)
For every s h T l q as real
Assume canonicalGaussian(P,X,s,h,T)
Assume s ≠ 0
Assume 0 < l
Assume 0 < q
For every z t r as real
Assume 0 ≤ r
Show fieldOmission(P,q,X,l,r,z,t) = l/(l+2*h)*exp(-2*r/l)
```

### Optimal radius for a synchronized snapshot

[C19 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L899)

Delay grows as r/v. The last line identifies exactly when a positive radius is worthwhile.

```text
For every probability space W with law P
For every X as field(W)
For every s h T l q v as real
Assume canonicalGaussian(P,X,s,h,T)
Assume s ≠ 0
Assume 0 < l
Assume 0 < q
Assume 0 < v
For every z t as real
Let R = realMap(r,fieldLoss(P,q,X,l,r,r/v,z,t))
Let x = l/2*max(ln((l+v*T)/(l+2*h)),0)
Also
  For every r as real
  Assume 0 ≤ r
  Assume r ≠ x
  Show R(x) < R(r)
Show 0 < x iff 2*h < v*T
```

### How the radius changes

[C19b · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/main-v3.tex#L899)

In the positive-radius regime vary one of T, v, h and l at a time, holding the other three fixed.

```text
For every l h v T as real
Assume 0 < l
Assume 0 < h
Assume 0 < v
Assume 0 < T
Assume 2*h < v*T
Let x = optimalRadius(l,h,v,T)
Also
  For every a as real
  Assume T < a
  Show x < optimalRadius(l,h,v,a)
Also
  For every b as real
  Assume v < b
  Show x < optimalRadius(l,h,b,T)
Also
  For every c as real
  Assume h < c
  Assume 2*c < v*T
  Show optimalRadius(l,c,v,T) < x
Also
  For every d as real
  Assume l < d
  Show x < optimalRadius(d,h,v,T)
```

### Projection onto the admissible policies

[C01 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/technical-appendices-v3.tex#L147)

The first branch uses a probability law. The separate graph identity only needs a measure and places no finiteness restriction on the agent set.

```text
Also
  For every agent set I and finite action set A with decidable action equality, plus probability space W with law P
  For every Q as matrix(A)
  For every a as assignment(A,I)
  For every F1 as information(I,W)
  For every b as randomVector(W,A)
  For every c as randomVariable(W)
  Assume positiveDefinite(Q)
  Assume every(i,subSigmaAlgebra(F1(i)))
  Assume squareIntegrable(b,P)
  Assume integrable(c,P)
  Let x = idealAction(Q,b)
  Let S = policies(P,a,F1)
  Show closedLinearSpace(P,S)
  Show someValue(p,projection(P,Q,S,x,p))
  Also
    For every p as randomVector(W,A)
    Assume projection(P,Q,S,x,p)
    Also
      For every u in S
      Show cost(P,Q,b,c,p) ≤ cost(P,Q,b,c,u)
    Also
      For every u in S
      Assume cost(P,Q,b,c,u) ≤ cost(P,Q,b,c,p)
      Show almostEqual(P,u,p)
    Show informationRegret(P,Q,a,x,F1) = 1/2 * normSquared(P,Q,x-p)
Also
  For every agent set I and finite sets K of states and A of actions and measurable space W
  For every M as team(I,K,A)
  For every P as measure(W)
  For every r as radius
  For every Y X as randomVector(W,K)
  Show regret(M,P,r,Y,X) = informationRegret(P,weights(M),actor(M),target(M,X),map(i,observedEvents(atAgent(observations(M,r,Y),i))))
```

### Coupled conditional equations

[C02 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/technical-appendices-v3.tex#L220)

Each action uses the information of its actor. Optimality here includes uniqueness up to almost-sure equality.

```text
For every agent set I and finite action set A with decidable equality on both, plus probability space W with law P
For every Q as matrix(A)
For every a as assignment(A,I)
For every F1 as information(I,W)
For every b as randomVector(W,A)
For every c as randomVariable(W)
Assume positiveDefinite(Q)
Assume every(i,subSigmaAlgebra(F1(i)))
Assume squareIntegrable(b,P)
Assume integrable(c,P)
Let x = idealAction(Q,b)
Let S = policies(P,a,F1)
Also
  For every p as randomVector(W,A)
  Assume projection(P,Q,S,x,p)
  Show residualMeansZero(P,Q,a,F1,b,p)
Also
  For every u in S
  Assume residualMeansZero(P,Q,a,F1,b,u)
  Also
    For every v in S
    Show cost(P,Q,b,c,u) ≤ cost(P,Q,b,c,v)
  Also
    For every v in S
    Assume cost(P,Q,b,c,v) ≤ cost(P,Q,b,c,u)
    Show almostEqual(P,v,u)
Also
  For every u in S
  Show residualMeansZero(P,Q,a,F1,b,u) iff blockEquations(P,Q,a,F1,b,u)
```

### Common observation

[C03 · original passage](https://github.com/ANRGUSC/TINA/blob/fb39d6f615e823e8fa8d620932bdaad3f6a18ab7/submissions/arxiv-v3/technical-appendices-v3.tex#L220)

Every actor observes the same Z. The conditional mean is of the entire ideal action.

```text
For every agent set I and finite action set A with decidable action equality, plus measurable spaces W and O
For every probability law P on W
For every Q as matrix(A)
For every a as assignment(A,I)
For every Z as assignment(W,O)
For every b as randomVector(W,A)
For every c as randomVariable(W)
Assume positiveDefinite(Q)
Assume measurable(Z)
Assume squareIntegrable(b,P)
Assume integrable(c,P)
Let x = idealAction(Q,b)
Let S = policies(P,a,map(i,observedEvents(Z)))
Let m = conditionalMean(P,x,Z)
Show m in S
Also
  For every u in S
  Show cost(P,Q,b,c,m) ≤ cost(P,Q,b,c,u)
Also
  For every u in S
  Assume cost(P,Q,b,c,u) ≤ cost(P,Q,b,c,m)
  Show almostEqual(P,u,m)
```

## Markov definitions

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

### First loss of support

[FirstChange · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L209)

The three branches cover positive, negative and zero persistence. With negative persistence and equal stationary masses, neither constant remains at the threshold.

```text
For every m as binaryChain
Let A = mass00(m)
Let B = mass11(m)
Let C = crossMass(m)
Let p = zeroMass(m)
Let q = oneMass(m)
Also
  Assume 0 < persistence(m)
  Let d = (1-sqrt(1-4*C))/2
  Also
    For every D as real
    Assume 0 ≤ D
    Assume D < d
    Show uniqueSupport(m,D,map(w,always))
  Show uniqueSupport(m,d,map(w,first(w) = second(w)))
Also
  Assume persistence(m) < 0
  Let u = (C-sqrt(C^2-A*B))/max(A,B)
  Let d = u/(1+u)
  Also
    For every D as real
    Assume 0 ≤ D
    Assume D < d
    Show uniqueSupport(m,D,map(w,always))
  Show uniqueSupport(m,d,map(w,first(w) ≠ second(w) or (w = zeroPair and q < p) or (w = onePair and p < q)))
Also
  Assume persistence(m) = 0
  For every D as real
  Assume 0 ≤ D
  Assume D < min(p,q)
  Show uniqueSupport(m,D,map(w,always))
```

### Pair rates and variances

[PersistentPair · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L232)

Both first and second formulas are required at D=r in the formal target. The paper starts its second branch strictly above r. This is a stronger endpoint requirement to review.

```text
For every m as binaryChain
Assume 0 < persistence(m)
Let A = mass00(m)
Let B = mass11(m)
Let C = crossMass(m)
Let P = pairLaw(m)
Let r = (1-sqrt(1-4*C))/2
Let d = min(zeroMass(m),oneMass(m))
Let S = A+B
Show 0 < r
Show r < d
Also
  For every D as real
  Assume 0 ≤ D
  Assume D ≤ r
  Let u = D/(1-D)
  Let Z = map(x,(1+u)^2*P(x))
  Show pairRate(P,D,(-average(P,map(x,ln(P(x))))-2*entropyNats(D))/ln(2))
  Show achievesGibbs(P,pairPrior(A,B,C,u),D,u,Z)
  Show pairVariance(P,D,u,Z) = variance(P,map(x,-logTwo(P(x))))
Also
  For every D as real
  Assume r ≤ D
  Assume D < d
  Let e = (D-C)/S
  Let u = sqrt(e/(1-e))
  Let q = reducedPrior(A,B,u)
  Let Z = reducedNormal(A,B,u)
  Show pairRate(P,D,S*(entropyNats(B/S)-entropyNats(e))/ln(2))
  Show achievesGibbs(P,q,D,u,Z)
  Show every(w,0 < q(w) iff first(w) = second(w))
  Also
    For every t as pairWeights
    For every J as pairJoint
    Assume minimizesInformation(P,t,J,D)
    Show t = q
  Show pairVariance(P,D,u,Z) = pairClassVariance(A,B,C,-logTwo(A*(1+u^2)/S),-logTwo(u),-logTwo(B*(1+u^2)/S))
Also
  For every D as real
  Assume d ≤ D
  Show pairRate(P,D,0)
  Show achievesGibbs(P,pointMass(majorityPair(m)),D,1,map(x,1))
  Show pairVariance(P,D,1,map(x,1)) = 0
Also
  Assume zeroMass(m) ≠ oneMass(m)
  For every t as pairWeights
  For every L as pairJoint
  Assume every(x,every(y,0 ≤ L(x,y)))
  Assume every(x,sum(y,L(x,y)) = P(x))
  Assume every(y,sum(x,L(x,y)) = t(y))
  Assume expectedDistance(L) ≤ 2*d
  Assume information(P,t,L) = 0
  Show t = pointMass(majorityPair(m))
```

### When a backward channel exists

[Recurrence · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L419)

H(n) is the paper’s H with index n+1. H may depend on D, whereas d works for every D. The recurrence needs every preceding strict test including n itself. Equality is allowed at the last feasibility test.

```text
For every p as real
Assume 0 < p
Assume p < 1/2
Let r = 1-2*p
Also
  For every D as real
  Assume 0 < D
  Assume D < 1/2
  Let z = 1-2*D
  There exists H as sequence
  Show every(n,maximumMoment(p,z,n,H(n)))
  Show H(0) = 0
  Also
    For every n as natural
    Assume throughIndex(j,n,H(j) < z)
    Show H(n+1) = r*((1-z*H(n))/(z-H(n)))
  Show every(n,backwardFeasible(p,D,n+1) iff inverseNonnegative(p,z,n+1))
  Show every(n,backwardFeasible(p,D,n+1) iff (belowIndex(j,n,H(j) < z) and H(n) ≤ z))
Show grayThreshold(p) = (1-sqrt(1-(p/(1-p))^2))/2
There exists d as sequence
Show every(n,0 ≤ d(n) and d(n) ≤ 1/2)
Show nonincreasing(d)
Also
  For every n as natural
  For every D as real
  Assume 0 < D
  Assume D < 1/2
  Show backwardFeasible(p,D,n+1) iff D ≤ d(n)
Show tends(d,grayThreshold(p))
```

### Variance of block surprise

[FiniteBlockVarentropy · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L444)

n counts transitions. A path contains n+1 bits. Its first component is the first bit and its second is the remaining path.

```text
For every m as binaryChain
Let r = persistence(m)
Let g = edgeCovariance(m)
Let k = initialCovariance(m)
Let L = edgeVariance(m)+2*g/(1-r)
Let c = initialVariance(m)-edgeVariance(m)+2*k/(1-r)-2*g*(1/(1-r)+1/(1-r)^2)
Also
  For every n as natural
  For every w as paths(n+1)
  Show -logTwo(pathLaw(m,n,w)) = initialSurprise(m,first(w))+edgeSum(m,first(w),n,second(w))
Also
  For every n as natural
  Let N = asReal(n)
  Show blockVariance(m,n) = initialVariance(m)+N*edgeVariance(m)+2*g*sumBefore(i,n-1,(N-asReal(i)-1)*r^i)+2*k*sumBefore(i,n,r^i)
Also
  For every n as natural
  For every D as real
  For every q as pathWeights(n+1)
  Assume backwardPoint(m,n,D,q)
  Show tiltedVariance(m,n,D,q) = blockVariance(m,n)
Show tends(sequenceOf(n,blockVariance(m,n)/(asReal(n)+1)),L)
Also
  Assume 0 < abs(r)
  Assume abs(r) < 1
  Show boundedOrder(sequenceOf(n,blockVariance(m,n)/(asReal(n)+1)-L-c/(asReal(n)+1)),sequenceOf(n,abs(r)^n/(asReal(n)+1)))
```

### Separating two adjacent scores

[OneCut · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L518)

The two pieces have lengths i+1 and j+1. They share a transition in their joint law. The independence claim concerns scores, not words.

```text
For every p t as real
Assume 0 < p
Assume p < 1/2
Assume 0 ≤ t
For every i j as natural
For every a as wordWeights(i)
For every b as wordWeights(j)
For every c as jointWeights(i,j)
Assume optimalPrior(sourceLaw(p,i),t,distance(i),a)
Assume optimalPrior(sourceLaw(p,j),t,distance(j),b)
Assume optimalPrior(adjacentLaw(p,i,j),t,jointDistance(i,j),c)
Let L = score(t,distance(i),a)
Let R = score(t,distance(j),b)
Let J = score(t,jointDistance(i,j),c)
Show independentScores(p,L,R)
Show average(adjacentLaw(p,i,j),map(w,(J(w)-L(first(w))-R(second(w)))^2)) ≤ 1-2*p
```

### A common limit over block lengths

[VarianceLimit · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L525)

One continuous curve f works at every multiplier. At differentiability points the normalized variance limit is required for every choice of maximizing multipliers and optimal priors.

```text
For every p as real
Assume 0 < p
Assume p < 1/2
There exists f as curve
Show continuousOn(f,nonnegative)
Show f(0) = 0
Show every(t,0 < t implies 0 < f(t))
Also
  For every t as real
  Assume 0 ≤ t
  For every n as natural
  For every q as wordWeights(n)
  Assume optimalPrior(sourceLaw(p,n),t,distance(n),q)
  Show abs(deviation(p,t,n,q)-f(t)) ≤ (1+sqrt(2))*sqrt((1-2*p)/(asReal(n)+1))
Also
  For every D as real
  Assume 0 < D
  Assume D < 1/2
  Show tends(sequenceOf(n,blockRate(p,n,D)),rate(p,D))
  For every a as real
  Assume hasDerivative(rate(p),a,D)
  Let t = -ln(2)*a
  Show 0 < f(t)^2/ln(2)^2
  Show every(n,someValue(b,bestSlope(p,D,n,b)))
  For every T as sequence
  For every q as family
  Assume every(n,bestSlope(p,D,n,T(n)))
  Assume every(n,optimalPrior(sourceLaw(p,n),T(n),distance(n),q(n)))
  Show tends(sequenceOf(n,deviation(p,T(n),n,q(n))^2/ln(2)^2),f(t)^2/ln(2)^2)
```

### A strictly positive lower bound

[QuantitativePositivity · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L550)

The witness W is common to all families of optimal priors.

```text
For every p t as real
Assume 0 < p
Assume p < 1/2
Assume 0 < t
There exists W as real
Show 0 < W
Show (1-2*p)*sqrt(p*(1-p))/2*(2*ln(cosh(t/2))/t)^4 ≤ W
For every q as family
Assume every(n,optimalPrior(sourceLaw(p,n),t,distance(n),q(n)))
Show tends(sequenceOf(n,deviation(p,t,n,q(n))),W)
```

### A one-sided operational bound

[LowDistortionConverse · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L590)

Every strictly smaller a is eventually beaten. This expresses a lower limit, even if the sequence is unbounded.

```text
For every p D e as real
Assume 0 < p
Assume p < 1/2
Assume 0 < D
Assume D ≤ grayThreshold(p)
Assume 0 < e
Assume e < 1
Let V = p*(1-p)*(ln((1-p)/p)/ln(2))^2
For every a as real
Assume a < sqrt(V)*upperQuantile(e)
Show eventually(n,a < sqrt(asReal(n)+1)*(operationalRate(p,D,e,n)-rate(p,D)))
```

### Operational dispersion — OPEN CONJECTURE

[DispersionConjecture · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L489)

A proposed reading only. V is chosen before the error tolerance e and must work for every e. The last line multiplies the rate gap by the square root of the path length, moving the little-o remainder into a convergence claim. No pre-existing target or proof is available.

```text
For every p D as real
Assume 0 < p
Assume p < 1/2
Assume 0 < D
Assume D < 1/2
For every a as real
Assume hasDerivative(rate(p),a,D)
There exists V as real
Show 0 < V
Also
  For every T as sequence
  For every q as family
  Assume every(n,bestSlope(p,D,n,T(n)))
  Assume every(n,optimalPrior(sourceLaw(p,n),T(n),distance(n),q(n)))
  Show tends(sequenceOf(n,deviation(p,T(n),n,q(n))^2/ln(2)^2),V)
For every e as real
Assume 0 < e
Assume e < 1
Show tends(sequenceOf(n,sqrt(asReal(n)+1)*(operationalRate(p,D,e,n)-rate(p,D))),sqrt(V)*upperQuantile(e))
```

### Three-symbol transitions

[ThreeSymbol · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L287)

The first transition d belongs to the six-word support. The second h belongs to the two-word support. Each branch uses the same channel for its rate and variance.

| Distortion | Support | Normalizer regime |
| --- | --- | --- |
| 0 ≤ D < d | 8 | full |
| d ≤ D < h | 6 | full at d, then middle |
| h ≤ D < 1/2 | 2 | constant words |

```text
For every p as real
Assume 0 < p
Assume p < 1/2
Let a0 = (1-p)^2
Let a1 = 2*p*(1-p)
Let S = a0+a1
Let d = (1-sqrt(1-4*p^2))/2
Let f = d/(1-d)
Let g = 2*p/(1+sqrt(1-4*p^2))
Let h = constantCost(p,g)/3
Also
  Show 0 < d
  Show d < h
  Show h < 1/2
  Show 0 < f
  Show f < g
  Show g < 1
Also
  For every a b as real
  Assume 0 ≤ a
  Assume a < b
  Show middleCost(p,a) < middleCost(p,b)
  Show constantCost(p,a) < constantCost(p,b)
Also
  For every D u as real
  Assume 0 ≤ u
  Show 3*D = middleCost(p,u) iff (3*D-p^2)*(1+u)*(1+u+u^2) = u*(1+u+u^2)+(1-p^2)*u*(1+2*u)*(1+u)
  Show 3*D = constantCost(p,u) iff 3*D*(1+u^3) = a0*3*u^3+(1-a0)*(1+2*u)*(1-u+u^2)
Also
  For every D as real
  Assume 0 ≤ D
  Assume D ≤ d
  Let u = D/(1-D)
  Let q = fullPrior(p,D)
  Show every(y,0 < q(y) iff (changes(y) < 2 or D < d))
  Show activeCount(q) = when(D < d,8,6)
  Let Z = map(x,(1+u)^3*tripleLaw(p,x))
  Let R = 1+2*binaryEntropy(p)-3*binaryEntropy(D)
  Let V = 2*flipVariance(p)
  Also
    Let P = tripleLaw(p)
    Let J = jointLaw(P,Z,q,tripleDistance,u)
    Show every(x,tripleNormal(q,u,x) = Z(x))
    Show channelCost(tripleDistance,J) = 3*D
    Show optimalChannel(P,q,tripleDistance,J,3*D)
    Also
      For every t as tripleWeights
      For every L as tripleJoint
      Assume optimalChannel(P,t,tripleDistance,L,3*D)
      Show t = q
    Show information(P,q,J)/ln(2) = R
    Show tripleTilt(p,3*D,u,Z) = V
Also
  For every D as real
  Assume d < D
  Assume D < h
  There exists u in openInterval(f,g)
  Show middleCost(p,u) = 3*D
  Show forMembers(v,openInterval(f,g),middleCost(p,v) = 3*D implies v = u)
  Let q = sixPrior(p,u)
  Let H = (1+u)*(1+u+u^2)/2
  Let a = a0*H/S
  Let b = a1*H/(2*S)
  Let c = (u+u^2)/2
  Show every(y,0 < q(y) iff changes(y) < 2)
  Show activeCount(q) = 6
  Let Z = byChanges(a,b,c)
  Let R = 3*D*logTwo(u)-tripleMean(p,logTwo(a),logTwo(b),logTwo(c))
  Let V = tripleVariance(p,-logTwo(a),-logTwo(b),-logTwo(c))
  Also
    Let P = tripleLaw(p)
    Let J = jointLaw(P,Z,q,tripleDistance,u)
    Show every(x,tripleNormal(q,u,x) = Z(x))
    Show channelCost(tripleDistance,J) = 3*D
    Show optimalChannel(P,q,tripleDistance,J,3*D)
    Also
      For every t as tripleWeights
      For every L as tripleJoint
      Assume optimalChannel(P,t,tripleDistance,L,3*D)
      Show t = q
    Show information(P,q,J)/ln(2) = R
    Show tripleTilt(p,3*D,u,Z) = V
Also
  For every D as real
  Assume h ≤ D
  Assume D < 1/2
  There exists u in leftClosed(g,1)
  Show constantCost(p,u) = 3*D
  Show forMembers(v,leftClosed(g,1),constantCost(p,v) = 3*D implies v = u)
  Let q = classPrior(1,0,0)
  Let a = (1+u^3)/2
  Let b = (u+u^2)/2
  Show every(y,q(y) = when(changes(y) = 0,1/2,0))
  Show activeCount(q) = 2
  Let Z = byChanges(a,b,b)
  Let R = 3*D*logTwo(u)-tripleMean(p,logTwo(a),logTwo(b),logTwo(b))
  Let V = tripleVariance(p,-logTwo(a),-logTwo(b),-logTwo(b))
  Also
    Let P = tripleLaw(p)
    Let J = jointLaw(P,Z,q,tripleDistance,u)
    Show every(x,tripleNormal(q,u,x) = Z(x))
    Show channelCost(tripleDistance,J) = 3*D
    Show optimalChannel(P,q,tripleDistance,J,3*D)
    Also
      For every t as tripleWeights
      For every L as tripleJoint
      Assume optimalChannel(P,t,tripleDistance,L,3*D)
      Show t = q
    Show information(P,q,J)/ln(2) = R
    Show tripleTilt(p,3*D,u,Z) = V
  Show tripleTilt(p,3*D,u,Z) = a0*(1-a0)*logTwo(a/b)^2
```

### Three-class variance identity

[ThreeDisplay · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L287)

The display also applies to arbitrary strictly positive class normalizers.

```text
For every p D u as real
For every Z as threeValues
Assume every(i,0 < Z(i))
Show tiltThree(p,3*D,u,threeLevels(Z(0),Z(1),Z(2))) = pairwiseVariance(threeWeights(p),Z)
```

### Four-symbol allocation and rates

[FourSymbol · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L345)

Choose w,e,o once for all u,t. Choose h afresh inside each parity group. In the distortion branch choose u and t for each D. The last branch treats both entry and exit.

Read in four stages. Allocate the two group masses, optimize their split, match the distortion budget, then test the support boundary.

```text
For every p as real
Assume 0 < p
Assume p < 1/2
Show every(i,every(j,i ≤ j implies (j < 4 implies evenWeights(p,j) ≤ evenWeights(p,i))))
Show every(i,every(j,i ≤ j implies (j < 2 implies oddWeights(p,j) ≤ oddWeights(p,i))))
There exists w as allocations
There exists e o as levels
Also
  For every u in unitInterior
  For every t in unitInterval
  Let k = (1+u^4)/2-u^2
  Let B = realMap(x,u^2*x+(u+u^3)/2*(1-x))
  Let a = B(t)/k
  Let b = B(1-t)/(k/2)
  Let W = w(u,t)
  Also
    Let S = evenWeights(p)
    Let N = 4
    Let m = t
    Let c = a
    Let r = e(u,t)
    Let z = clipped(S,r,c)
    Also
      There exists h as natural
      Show 1 ≤ h
      Show h ≤ N
      Show r = prefixRatio(S,m,c,h)
      Show every(j,1 ≤ j implies (j ≤ N implies prefixRatio(S,m,c,j) ≤ r))
      Show m = 0 implies h = 1
    Show 0 < r
    Show sumBefore(i,N,z(i)) = m
    Show belowIndex(i,N,0 < z(i) iff i < positiveCount(N,z))
    Also
      Assume m = 0
      Show r = S(0)/c
      Show belowIndex(i,N,z(i) = 0)
  Also
    Let S = oddWeights(p)
    Let N = 2
    Let m = 1-t
    Let c = b
    Let r = o(u,t)
    Let z = clipped(S,r,c)
    Also
      There exists h as natural
      Show 1 ≤ h
      Show h ≤ N
      Show r = prefixRatio(S,m,c,h)
      Show every(j,1 ≤ j implies (j ≤ N implies prefixRatio(S,m,c,j) ≤ r))
      Show m = 0 implies h = 1
    Show 0 < r
    Show sumBefore(i,N,z(i)) = m
    Show belowIndex(i,N,0 < z(i) iff i < positiveCount(N,z))
    Also
      Assume m = 0
      Show r = S(0)/c
      Show belowIndex(i,N,z(i) = 0)
  Show W = joinGroups(clipped(evenWeights(p),e(u,t),a),clipped(oddWeights(p),o(u,t),b))
  Show W in slice(t)
  Show oddTotal(W) = 1-t
  Show every(i,classNormal(u,W,i) = baseTerm(u,W,i)+factor(u,i)*W(i))
  Show maximizes(objective(p,u),slice(t),W)
Also
  For every u in unitInterior
  Let G = realMap(t,paritySlope(u,ratios(p,u,w(u,t)),e(u,t),o(u,t)))
  Let F = realMap(t,objective(p,u,w(u,t)))
  Show forMembers(t,unitInterval,derivativeWithin(F,G(t),unitInterval,t))
  Show forMembers(t,unitInterval,forMembers(x,unitInterval,F(x) ≤ F(t)+G(t)*(x-t)))
  Also
    There exists t in unitInterval
    Show (t = 0 and G(t) ≤ 0) or (t = 1 and 0 ≤ G(t)) or G(t) = 0
  Also
    For every t in unitInterval
    Assume (t = 0 and G(t) ≤ 0) or (t = 1 and 0 ≤ G(t)) or G(t) = 0
    Show maximizes(objective(p,u),simplex,w(u,t))
    For every v in simplex
    Assume maximizes(objective(p,u),simplex,v)
    Show v = w(u,t)
Also
  For every D in openInterval(asReal(0),1/2)
  There exists u in unitInterior
  There exists t in unitInterval
  Let W = w(u,t)
  Let g = paritySlope(u,ratios(p,u,W),e(u,t),o(u,t))
  Show (t = 0 and g ≤ 0) or (t = 1 and 0 ≤ g) or g = 0
  Let Z = map(x,classNormal(u,W,classOf(x)))
  Let P = fourLaw(p)
  Let q = fourPrior(W)
  Let J = jointLaw(P,Z,q,fourDistance,u)
  Show every(x,sum(y,q(y)*u^fourDistance(x,y)) = Z(x))
  Also
    For every i as classes
    Show hasDerivative(map(v,baseTerm(v,W,i)),baseDerivative(u,W,i),u)
    Show hasDerivative(map(v,factor(v,i)),factorDerivative(u,i),u)
  Show 4*D = u*sum(i,classMass(p,i)*((baseDerivative(u,W,i)+factorDerivative(u,i)*W(i))/classNormal(u,W,i)))
  Show channelCost(fourDistance,J) = 4*D
  Show optimalChannel(P,q,fourDistance,J,4*D)
  Show information(P,q,J)/ln(2) = 4*D*logTwo(u)-sum(i,classMass(p,i)*logTwo(classNormal(u,W,i)))
  Show variance(P,map(x,4*D*logTwo(u)-logTwo(Z(x)))) = fourVariance(p,u,W)
Also
  Let S = graphOfOptima(p)
  For every i as classes
  For every x in S
  Assume approachedByInactive(x,S,i)
  Assume approachedByActive(x,S,i)
  Show weightAt(x,i) = 0
  Show classNormal(first(x),ratios(p,first(x),second(x)),i) = 1
```

### Six-class variance identity

[FourDisplay · original passage](https://github.com/ANRGUSC/markov-block-hierarchy-proof-atlas/blob/43e9c0b1556e4fee4560b6154cd3cd470ec18f9f/paper/Block_Hierarchy_General_K.tex#L345)

w may be any probability vector on the six classes.

```text
For every p D u as real
For every w as fourWeights
Assume 0 < u
Assume every(i,0 ≤ w(i))
Assume sum(i,w(i)) = 1
Show variance(fourSource(p),map(x,4*D*logTwo(u)-logTwo(fourNormal(u,w,fourOrbit(x))))) = pairwiseVariance(fourMasses(p),fourNormal(u,w))
```
