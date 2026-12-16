import Lake
open Lake DSL
package rosettaMath
@[default_target] lean_lib RosettaMath
require mathlib from git "https://github.com/leanprover-community/mathlib4.git" @ "v4.36.0"
