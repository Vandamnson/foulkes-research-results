import FirstStrip.Axis
import FirstStrip.Geometric
import FirstStrip.Fill
import FirstStrip.Four
import FirstStrip.Euler
import FirstStrip.Small
import FirstStrip.Partition
import FirstStrip.Seed
import FirstStrip.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.FirstStrip.third_val
#print axioms FixedRank.FirstStrip.third_val
#check FixedRank.FirstStrip.recover
#print axioms FixedRank.FirstStrip.recover
#check FixedRank.FirstStrip.axis_weight
#print axioms FixedRank.FirstStrip.axis_weight
#check FixedRank.FirstStrip.axis
#print axioms FixedRank.FirstStrip.axis
#check FixedRank.FirstStrip.fill
#print axioms FixedRank.FirstStrip.fill
#check FixedRank.FirstStrip.fourth
#print axioms FixedRank.FirstStrip.fourth
#check FixedRank.FirstStrip.three_two
#print axioms FixedRank.FirstStrip.three_two
#check FixedRank.FirstStrip.two_two
#print axioms FixedRank.FirstStrip.two_two
#check FixedRank.FirstStrip.three_four
#print axioms FixedRank.FirstStrip.three_four
#check FixedRank.FirstStrip.augment
#print axioms FixedRank.FirstStrip.augment
#check FixedRank.FirstStrip.partition_bound
#print axioms FixedRank.FirstStrip.partition_bound
#check FixedRank.FirstStrip.ratio
#print axioms FixedRank.FirstStrip.ratio
#check FixedRank.FirstStrip.head_bound
#print axioms FixedRank.FirstStrip.head_bound
#check FixedRank.FirstStrip.tail_bound
#print axioms FixedRank.FirstStrip.tail_bound
#check FixedRank.FirstStrip.partition_small
#print axioms FixedRank.FirstStrip.partition_small
#check FixedRank.FirstStrip.seed
#print axioms FixedRank.FirstStrip.seed
#check FixedRank.FirstStrip.large
#print axioms FixedRank.FirstStrip.large
#check FixedRank.FirstStrip.beat
#print axioms FixedRank.FirstStrip.beat
#check FixedRank.FirstStrip.tail_mass
#print axioms FixedRank.FirstStrip.tail_mass
#check FixedRank.FirstStrip.strict
#print axioms FixedRank.FirstStrip.strict
#check FixedRank.FirstStrip.first_strip
#print axioms FixedRank.FirstStrip.first_strip
#check FixedRank.FirstStrip.schur_first
#print axioms FixedRank.FirstStrip.schur_first

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`FirstStrip).isPrefixOf mod.module then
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
  unless count == 9 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"FirstStrip audit passed for {total} theorem declarations in {count} modules"
