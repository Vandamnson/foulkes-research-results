import CubicTail.CubicSeed
import CubicTail.CubicSize
import CubicTail.CubicWins
import CubicTail.CubicBand
import Lean.Util.CollectAxioms
#check FixedRank.CubicTail.fraction
#print axioms FixedRank.CubicTail.fraction
#check FixedRank.CubicTail.lower
#print axioms FixedRank.CubicTail.lower
#check FixedRank.CubicTail.control
#print axioms FixedRank.CubicTail.control
#check FixedRank.CubicTail.wins
#print axioms FixedRank.CubicTail.wins
#check FixedRank.CubicTail.strict
#print axioms FixedRank.CubicTail.strict
#check FixedRank.CubicTail.band
#print axioms FixedRank.CubicTail.band
#check FixedRank.CubicTail.schur_band
#print axioms FixedRank.CubicTail.schur_band

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`CubicTail).isPrefixOf mod.module then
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
  logInfo m!"CubicTail audit passed for {total} theorem declarations in {count} modules"
