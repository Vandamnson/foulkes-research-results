import Pieces.Combine
import Pieces.Divide
import Pieces.Complete
import Lean.Util.CollectAxioms
#check FixedRank.Pieces.distribute
#print axioms FixedRank.Pieces.distribute
#check FixedRank.Pieces.rows
#print axioms FixedRank.Pieces.rows
#check FixedRank.Pieces.piece_bounds
#print axioms FixedRank.Pieces.piece_bounds
#check FixedRank.Pieces.split
#print axioms FixedRank.Pieces.split
#check FixedRank.Pieces.combine
#print axioms FixedRank.Pieces.combine
#check FixedRank.Pieces.interior_all_ratios
#print axioms FixedRank.Pieces.interior_all_ratios
#check FixedRank.Pieces.schur_interior_all_ratios
#print axioms FixedRank.Pieces.schur_interior_all_ratios
#check FixedRank.Pieces.exact_of_no_edge
#print axioms FixedRank.Pieces.exact_of_no_edge
#check FixedRank.Pieces.schur_iff_no_edge
#print axioms FixedRank.Pieces.schur_iff_no_edge
#check FixedRank.Pieces.frontier_step
#print axioms FixedRank.Pieces.frontier_step
#check FixedRank.Pieces.schur_iff_no_frontier_edge
#print axioms FixedRank.Pieces.schur_iff_no_frontier_edge

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Pieces).isPrefixOf mod.module then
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
  logInfo m!"Pieces audit passed for {total} theorem declarations in {count} modules"
