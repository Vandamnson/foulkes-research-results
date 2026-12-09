import WideEdge.Average
import WideEdge.Peak
import WideEdge.Slopes
import WideEdge.Transverse
import WideEdge.Ordinary
import WideEdge.Uniform
import WideEdge.Data
import WideEdge.Dense
import Lean.Util.CollectAxioms
#check FixedRank.WideEdge.power_lower_of_pos
#print axioms FixedRank.WideEdge.power_lower_of_pos
#check FixedRank.WideEdge.slope_upper
#print axioms FixedRank.WideEdge.slope_upper
#check FixedRank.WideEdge.transverse_lower
#print axioms FixedRank.WideEdge.transverse_lower
#check FixedRank.WideEdge.peak_bound
#print axioms FixedRank.WideEdge.peak_bound
#check FixedRank.WideEdge.peak
#print axioms FixedRank.WideEdge.peak
#check FixedRank.WideEdge.transverse
#print axioms FixedRank.WideEdge.transverse
#check FixedRank.WideEdge.uniform
#print axioms FixedRank.WideEdge.uniform
#check FixedRank.WideEdge.data
#print axioms FixedRank.WideEdge.data
#check FixedRank.WideEdge.discrepancy
#print axioms FixedRank.WideEdge.discrepancy
#check FixedRank.WideEdge.ordinary
#print axioms FixedRank.WideEdge.ordinary
#check FixedRank.WideEdge.dense
#print axioms FixedRank.WideEdge.dense
#check FixedRank.WideEdge.schur_dense
#print axioms FixedRank.WideEdge.schur_dense

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`WideEdge).isPrefixOf mod.module then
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
  unless count == 8 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"WideEdge audit passed for {total} theorem declarations in {count} modules"
