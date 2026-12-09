import ManyEuler.Encode
import ManyEuler.Geometric
import ManyEuler.Telescope
import ManyEuler.Estimate
import Lean.Util.CollectAxioms
#check FixedRank.ManyEuler.encode_val
#print axioms FixedRank.ManyEuler.encode_val
#check FixedRank.ManyEuler.recover
#print axioms FixedRank.ManyEuler.recover
#check FixedRank.ManyEuler.record_injective
#print axioms FixedRank.ManyEuler.record_injective
#check FixedRank.ManyEuler.recorded
#print axioms FixedRank.ManyEuler.recorded
#check FixedRank.ManyEuler.generating
#print axioms FixedRank.ManyEuler.generating
#check FixedRank.ManyEuler.evaluate
#print axioms FixedRank.ManyEuler.evaluate
#check FixedRank.ManyEuler.charge_mono
#print axioms FixedRank.ManyEuler.charge_mono
#check FixedRank.ManyEuler.weight
#print axioms FixedRank.ManyEuler.weight
#check FixedRank.ManyEuler.cap
#print axioms FixedRank.ManyEuler.cap
#check FixedRank.ManyEuler.radius_pos
#print axioms FixedRank.ManyEuler.radius_pos
#check FixedRank.ManyEuler.radius_lt
#print axioms FixedRank.ManyEuler.radius_lt
#check FixedRank.ManyEuler.activity_pos
#print axioms FixedRank.ManyEuler.activity_pos
#check FixedRank.ManyEuler.activity_le
#print axioms FixedRank.ManyEuler.activity_le
#check FixedRank.ManyEuler.activity_sum
#print axioms FixedRank.ManyEuler.activity_sum
#check FixedRank.ManyEuler.line
#print axioms FixedRank.ManyEuler.line
#check FixedRank.ManyEuler.split
#print axioms FixedRank.ManyEuler.split
#check FixedRank.ManyEuler.rectangle
#print axioms FixedRank.ManyEuler.rectangle

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`ManyEuler).isPrefixOf mod.module then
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
  logInfo m!"ManyEuler audit passed for {total} theorem declarations in {count} modules"
