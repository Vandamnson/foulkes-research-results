import CubeBand.CubeFill
import CubeBand.CubeMargin
import CubeBand.CubeScale
import CubeBand.CubeSeed
import CubeBand.CubeTotal
import CubeBand.LinearBand
import Lean.Util.CollectAxioms
#check FixedRank.CubeBand.fill
#print axioms FixedRank.CubeBand.fill
#check FixedRank.CubeBand.margin
#print axioms FixedRank.CubeBand.margin
#check FixedRank.CubeBand.scale
#print axioms FixedRank.CubeBand.scale
#check FixedRank.CubeBand.lower
#print axioms FixedRank.CubeBand.lower
#check FixedRank.CubeBand.total
#print axioms FixedRank.CubeBand.total
#check FixedRank.CubeBand.wins
#print axioms FixedRank.CubeBand.wins
#check FixedRank.CubeBand.strict
#print axioms FixedRank.CubeBand.strict
#check FixedRank.CubeBand.band
#print axioms FixedRank.CubeBand.band
#check FixedRank.CubeBand.schur_band
#print axioms FixedRank.CubeBand.schur_band

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`CubeBand).isPrefixOf mod.module then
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
  logInfo m!"CubeBand audit passed for {total} theorem declarations in {count} modules"
