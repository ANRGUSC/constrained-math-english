real ℝ
natural ℕ
sequence (ℕ → ℝ)
curve (ℝ → ℝ)
asReal ($1 : ℝ)
abs abs
ln Real.log
exp Real.exp
sqrt Real.sqrt
cosh Real.cosh
min min
max max
openInterval Set.Ioo
closedInterval Set.Icc
leftClosed Set.Ico
nonnegative (Set.Ici (0:ℝ))
unitInterval (Set.Icc (0:ℝ) 1)
unitInterior (Set.Ioo (0:ℝ) 1)
every ∀ $1, $2
someValue ∃ $1, $2
belowIndex ∀ $1 < $2, $3
throughIndex ∀ $1 ≤ $2, $3
forMembers ∀ $1 ∈ $2, $3
map fun $1 => $2
realMap fun $1 : ℝ => $2
sequenceOf fun $1 : ℕ => $2
sum ∑ $1, ($2)
sumBefore ∑ $1 ∈ Finset.range ($2), ($3)
when if $1 then $2 else $3
tends Filter.Tendsto ($1) Filter.atTop (nhds ($2))
eventually ∀ᶠ $1 : ℕ in Filter.atTop, $2
derivative deriv
hasDerivative HasDerivAt
continuousOn ContinuousOn
maximizes IsMaxOn
first ($1).1
second ($1).2
