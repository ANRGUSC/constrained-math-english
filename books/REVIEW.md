# Reading the two books without Lean

Two independent AI agents acted as mathematically trained readers. No humans participated. The agents were given no implementation, previous conversation, Lean declarations or source papers. This is formative usability feedback. It gives no population comprehension estimate, calibration or evidence that the translation is mathematically faithful.

## First pass

The first reader saw only the two bare controlled-text files. It correctly recovered two substantial distinctions.

* The local rule in TINA C12 realizes the formula at every outcome. Competitors with no higher loss must have the same output almost surely. This does not require identical functions on null events.
* In Recurrence, the sequence of maxima may depend on distortion. One nonincreasing threshold sequence must work across distortions. The final feasibility check is weak while the preceding tests are strict.

The reader could only guess the scale of the independent coordinates, the admissible delay, whether the crossing mass counted one or both words, the meanings of index guards and the units of the rates. It found the nested sibling branches in C12 difficult. It flagged the dispersion witness being inside the scope of the error tolerance.

We supplied explicit domains in place of inferred types, changed the term series to sequenceOf, added scope rules, headings, definitions, units and boundary notes, unified the threshold terminology, and moved the dispersion witness outside the final quantifier. The witness must now work for all error tolerances. The conjecture remains open.

## Fresh reading with the guide

A different agent saw only the assembled reading guide and answered the five questions below. It also paraphrased C07 as exponential attenuation of the benefit of a fresh snapshot and OneCut as independence of optimized scores with a bound on squared residuals. These paraphrases captured the core conclusions.

| Question | Response, condensed | Assessment |
| --- | --- | --- |
| Is negative delay allowed in C07? | No. Zero is allowed. | Correct |
| What if the cap in C16 is zero? | Only zero is feasible. The strict comparison has no competitors. | Correct |
| What happens at the persistent pair threshold? | Both formulas apply. Only the constants retain mass. | Correct for the formal reading |
| Why is the recurrence denominator nonzero? | All earlier tests including the current one are strict. Equality may allow final feasibility but prevents the step. | Correct |
| May the dispersion witness depend on the error tolerance? | No. One value works for all tolerances. | Correct |

The second reader judged the book usable as a reference. It found TINA easier and expected the Markov material to require information-theory fluency and frequent glossary consultation. It identified FourSymbol as the hardest passage. We then added a six-class table, a roadmap, a three-regime table, the one-sided derivative convention and the normalizer on unnormalized inputs. The two passes had different prompts and materials. There is no paired improvement statistic.

## Human study still needed

Recruit mathematicians unfamiliar with Lean, stratified by subject expertise. Randomize paper excerpts and controlled readings within participants, using disjoint claims to avoid memorization. Ask participants to recover domains and witness dependencies, decide boundary cases and distinguish statements with one altered hypothesis. Blind the graders to condition. Record time, errors, skipped questions, glossary lookups and self-reported difficulty. Include a separate group with both versions. Pre-register the primary endpoint and analyze uncertainty by participant and claim, keeping the two papers as development material.
