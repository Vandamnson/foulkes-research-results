import WiderStrip.Power
import WiderStrip.WideCost
import WiderStrip.WideFill
import WiderStrip.WideSeed
import WiderStrip.Total
import WiderStrip.Band
import Lean.Util.CollectAxioms
#check FixedRank.WiderStrip.fill
#print axioms FixedRank.WiderStrip.fill
#check FixedRank.WiderStrip.cost_word
#print axioms FixedRank.WiderStrip.cost_word
#check FixedRank.WiderStrip.cost_le
#print axioms FixedRank.WiderStrip.cost_le
#check FixedRank.WiderStrip.partition_exp
#print axioms FixedRank.WiderStrip.partition_exp
#check FixedRank.WiderStrip.margin
#print axioms FixedRank.WiderStrip.margin
#check FixedRank.WiderStrip.large
#print axioms FixedRank.WiderStrip.large
#check FixedRank.WiderStrip.total
#print axioms FixedRank.WiderStrip.total
#check FixedRank.WiderStrip.wins
#print axioms FixedRank.WiderStrip.wins
#check FixedRank.WiderStrip.strict
#print axioms FixedRank.WiderStrip.strict
#check FixedRank.WiderStrip.band
#print axioms FixedRank.WiderStrip.band
#check FixedRank.WiderStrip.schur_band
#print axioms FixedRank.WiderStrip.schur_band

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`WiderStrip).isPrefixOf mod.module then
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
  unless count == 6 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"WiderStrip audit passed for {total} theorem declarations in {count} modules"
