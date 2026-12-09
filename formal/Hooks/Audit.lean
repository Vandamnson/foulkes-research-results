import Hooks.Trinary
import Hooks.Alternating
import Hooks.MultiPoly
import Hooks.Extrapolate
import Hooks.Rotate
import Hooks.BinaryTail
import Hooks.LabelCard
import Hooks.ChoosePoly
import Hooks.Peel
import Hooks.ColumnRec
import Hooks.Formula
import Hooks.ColumnSum
import Hooks.HookZeros
import Hooks.Palette
import Hooks.Newton
import Hooks.PaletteWeight
import Hooks.Continue
import Hooks.ProfileSign
import Hooks.Profile
import Hooks.Extract
import Hooks.CleanConfig
import Hooks.Match
import Hooks.Finish
import Hooks.Tighten
import Lean.Util.CollectAxioms
#check FixedRank.Hooks.trinaryEquiv_weight
#print axioms FixedRank.Hooks.trinaryEquiv_weight
#check FixedRank.Hooks.column_continuation
#print axioms FixedRank.Hooks.column_continuation
#check FixedRank.Hooks.column_survivors
#print axioms FixedRank.Hooks.column_survivors
#check FixedRank.Hooks.column_swap
#print axioms FixedRank.Hooks.column_swap
#check FixedRank.third_le_one
#print axioms FixedRank.third_le_one
#check FixedRank.schur_third_le_one
#print axioms FixedRank.schur_third_le_one
#check FixedRank.failing_restriction
#print axioms FixedRank.failing_restriction

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Hooks).isPrefixOf mod.module then
      count := count + 1
      let mut localCount : Nat := 0
      for c in data.constants do
        if c.isAxiom then throwError "Project axiom {c.name}"
        if c.isTheorem then
          for dep in ← collectAxioms c.name do
            unless #[`propext, `Classical.choice, `Quot.sound].contains dep do
              throwError "Unexpected dependency {dep} in {c.name}"
          total := total + 1
          localCount := localCount + 1
      logInfo m!"Audited {mod.module}, {localCount} theorem declarations"
  unless count == 24 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Column audit passed for {total} theorem declarations in {count} modules"
