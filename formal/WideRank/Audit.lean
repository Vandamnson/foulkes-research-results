import WideRank.RankMargin
import WideRank.RankTotal
import WideRank.RankBand
import Lean.Util.CollectAxioms
#check FixedRank.WideRank.margin
#print axioms FixedRank.WideRank.margin
#check FixedRank.WideRank.total
#print axioms FixedRank.WideRank.total
#check FixedRank.WideRank.wins
#print axioms FixedRank.WideRank.wins
#check FixedRank.WideRank.strict
#print axioms FixedRank.WideRank.strict
#check FixedRank.WideRank.band
#print axioms FixedRank.WideRank.band
#check FixedRank.WideRank.schur_band
#print axioms FixedRank.WideRank.schur_band

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`WideRank).isPrefixOf mod.module then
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
  logInfo m!"WideRank audit passed for {total} theorem declarations in {count} modules"
