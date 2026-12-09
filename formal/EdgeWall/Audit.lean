import EdgeWall.Swap
import EdgeWall.LineGap
import EdgeWall.SinePair
import EdgeWall.Quadratic
import EdgeWall.SineError
import EdgeWall.Demands
import EdgeWall.Gap
import EdgeWall.Grouped
import Lean.Util.CollectAxioms
#check FixedRank.EdgeWall.lower
#print axioms FixedRank.EdgeWall.lower
#check FixedRank.EdgeWall.upper
#print axioms FixedRank.EdgeWall.upper
#check FixedRank.EdgeWall.line
#print axioms FixedRank.EdgeWall.line
#check FixedRank.EdgeWall.gap
#print axioms FixedRank.EdgeWall.gap
#check FixedRank.EdgeWall.sine_cubic
#print axioms FixedRank.EdgeWall.sine_cubic
#check FixedRank.EdgeWall.part1
#print axioms FixedRank.EdgeWall.part1
#check FixedRank.EdgeWall.part2
#print axioms FixedRank.EdgeWall.part2
#check FixedRank.EdgeWall.wave_identity
#print axioms FixedRank.EdgeWall.wave_identity
#check FixedRank.EdgeWall.sin_pair_bound
#print axioms FixedRank.EdgeWall.sin_pair_bound
#check FixedRank.EdgeWall.swaps_nonempty
#print axioms FixedRank.EdgeWall.swaps_nonempty
#check FixedRank.EdgeWall.swaps_fix
#print axioms FixedRank.EdgeWall.swaps_fix
#check FixedRank.EdgeWall.width_ge
#print axioms FixedRank.EdgeWall.width_ge
#check FixedRank.EdgeWall.correction_eq
#print axioms FixedRank.EdgeWall.correction_eq
#check FixedRank.EdgeWall.weyl_eq
#print axioms FixedRank.EdgeWall.weyl_eq
#check FixedRank.EdgeWall.grouped_phase
#print axioms FixedRank.EdgeWall.grouped_phase
#check FixedRank.EdgeWall.grouped
#print axioms FixedRank.EdgeWall.grouped
#check FixedRank.EdgeWall.grouped_data
#print axioms FixedRank.EdgeWall.grouped_data

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeWall).isPrefixOf mod.module then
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
  logInfo m!"EdgeWall audit passed for {total} theorem declarations in {count} modules"
