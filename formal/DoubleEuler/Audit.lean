import DoubleEuler.Record
import DoubleEuler.Rows
import DoubleEuler.Rectangle
import DoubleEuler.Cap
import Lean.Util.CollectAxioms
#check FixedRank.DoubleEuler.weight
#print axioms FixedRank.DoubleEuler.weight
#check FixedRank.DoubleEuler.cap
#print axioms FixedRank.DoubleEuler.cap
#check FixedRank.DoubleEuler.recover
#print axioms FixedRank.DoubleEuler.recover
#check FixedRank.DoubleEuler.record_injective
#print axioms FixedRank.DoubleEuler.record_injective
#check FixedRank.DoubleEuler.recorded
#print axioms FixedRank.DoubleEuler.recorded
#check FixedRank.DoubleEuler.generating
#print axioms FixedRank.DoubleEuler.generating
#check FixedRank.DoubleEuler.geom_le
#print axioms FixedRank.DoubleEuler.geom_le
#check FixedRank.DoubleEuler.geom_nonneg
#print axioms FixedRank.DoubleEuler.geom_nonneg
#check FixedRank.DoubleEuler.powers
#print axioms FixedRank.DoubleEuler.powers
#check FixedRank.DoubleEuler.geom_row
#print axioms FixedRank.DoubleEuler.geom_row
#check FixedRank.DoubleEuler.rectangular
#print axioms FixedRank.DoubleEuler.rectangular
#check FixedRank.DoubleEuler.split_log
#print axioms FixedRank.DoubleEuler.split_log
#check FixedRank.DoubleEuler.row_pos
#print axioms FixedRank.DoubleEuler.row_pos
#check FixedRank.DoubleEuler.full
#print axioms FixedRank.DoubleEuler.full
#check FixedRank.DoubleEuler.row_le
#print axioms FixedRank.DoubleEuler.row_le

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`DoubleEuler).isPrefixOf mod.module then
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
  unless count == 4 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"DoubleEuler audit passed for {total} theorem declarations in {count} modules"
