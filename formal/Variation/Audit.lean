import Variation.Bounds
import Variation.Multiplier
import Variation.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.Variation.single
#print axioms FixedRank.Variation.single
#check FixedRank.Variation.wave_bound
#print axioms FixedRank.Variation.wave_bound
#check FixedRank.Variation.angle_bound
#print axioms FixedRank.Variation.angle_bound
#check FixedRank.Variation.accumulate
#print axioms FixedRank.Variation.accumulate
#check FixedRank.Variation.majorant
#print axioms FixedRank.Variation.majorant
#check FixedRank.Variation.re_lt_of_decomp
#print axioms FixedRank.Variation.re_lt_of_decomp
#check FixedRank.Variation.variation
#print axioms FixedRank.Variation.variation
#check FixedRank.Variation.transfer
#print axioms FixedRank.Variation.transfer
#check FixedRank.Variation.sufficient
#print axioms FixedRank.Variation.sufficient

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Variation).isPrefixOf mod.module then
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
  unless count == 3 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Variation audit passed for {total} theorem declarations in {count} modules"
