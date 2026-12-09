import Errors.Control
import Errors.Distinct
import Errors.Uncapped
import Errors.Local
import Errors.Minor
import Errors.Peel
import Errors.PieriExpansion
import Errors.Universe
import Errors.ScalarDrop
import Errors.Slack
import Errors.Repeated
import Errors.OneMinor
import Errors.PieriInduction
import Errors.Remainder
import Errors.ScalarBudget
import Errors.TwoMinor
import Errors.Uniform
import Errors.Gap
import Errors.Support
import Lean.Util.CollectAxioms
#check FixedRank.Errors.schur_gap
#print axioms FixedRank.Errors.schur_gap
#check FixedRank.Errors.comparison_iff
#print axioms FixedRank.Errors.comparison_iff
#check FixedRank.Errors.support
#print axioms FixedRank.Errors.support
#check FixedRank.Errors.repeated
#print axioms FixedRank.Errors.repeated
#check FixedRank.Errors.scalar_card_le
#print axioms FixedRank.Errors.scalar_card_le
#check FixedRank.Errors.many_residual
#print axioms FixedRank.Errors.many_residual
#check FixedRank.Errors.one_residual
#print axioms FixedRank.Errors.one_residual
#check FixedRank.Errors.two_residual
#print axioms FixedRank.Errors.two_residual
#check FixedRank.Errors.contribution_minor
#print axioms FixedRank.Errors.contribution_minor
#check FixedRank.Errors.weightTerm_single
#print axioms FixedRank.Errors.weightTerm_single
#check FixedRank.Errors.chargeSum_single
#print axioms FixedRank.Errors.chargeSum_single
#check FixedRank.Errors.uniform_minor
#print axioms FixedRank.Errors.uniform_minor

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Errors).isPrefixOf mod.module then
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
  unless count == 19 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Errors audit passed for {total} theorem declarations in {count} modules"
