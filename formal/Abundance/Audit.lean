import Abundance.Magnitude
import Abundance.Target
import Lean.Util.CollectAxioms
#check FixedRank.Abundance.source_cap
#print axioms FixedRank.Abundance.source_cap
#check FixedRank.Abundance.growth
#print axioms FixedRank.Abundance.growth
#check FixedRank.Abundance.H_ge_one
#print axioms FixedRank.Abundance.H_ge_one
#check FixedRank.Abundance.mon_le_one
#print axioms FixedRank.Abundance.mon_le_one
#check FixedRank.Abundance.crossBase_lower
#print axioms FixedRank.Abundance.crossBase_lower
#check FixedRank.Abundance.size_lower
#print axioms FixedRank.Abundance.size_lower
#check FixedRank.Abundance.large_gain
#print axioms FixedRank.Abundance.large_gain
#check FixedRank.Abundance.calibrated_large
#print axioms FixedRank.Abundance.calibrated_large
#check FixedRank.Abundance.many
#print axioms FixedRank.Abundance.many

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Abundance).isPrefixOf mod.module then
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
  unless count == 2 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Abundance audit passed for {total} theorem declarations in {count} modules"
