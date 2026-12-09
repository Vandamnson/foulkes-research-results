import LongEdge.Target
import LongEdge.Diagonal
import LongEdge.Endpoint
import LongEdge.Extend
import LongEdge.First
import LongEdge.Tail
import LongEdge.Test
import LongEdge.Strip
import LongEdge.Ratio
import LongEdge.Radii
import LongEdge.Dense
import LongEdge.Escape
import Lean.Util.CollectAxioms
#check FixedRank.LongEdge.point
#print axioms FixedRank.LongEdge.point
#check FixedRank.LongEdge.count_free
#print axioms FixedRank.LongEdge.count_free
#check FixedRank.LongEdge.extend_target
#print axioms FixedRank.LongEdge.extend_target
#check FixedRank.LongEdge.shift
#print axioms FixedRank.LongEdge.shift
#check FixedRank.LongEdge.shifted_le
#print axioms FixedRank.LongEdge.shifted_le
#check FixedRank.LongEdge.small_t
#print axioms FixedRank.LongEdge.small_t
#check FixedRank.LongEdge.force_z
#print axioms FixedRank.LongEdge.force_z
#check FixedRank.LongEdge.endpoint
#print axioms FixedRank.LongEdge.endpoint
#check FixedRank.LongEdge.end_bound
#print axioms FixedRank.LongEdge.end_bound
#check FixedRank.LongEdge.slope
#print axioms FixedRank.LongEdge.slope
#check FixedRank.LongEdge.uniform
#print axioms FixedRank.LongEdge.uniform
#check FixedRank.LongEdge.log_eq
#print axioms FixedRank.LongEdge.log_eq
#check FixedRank.LongEdge.diagonal_step
#print axioms FixedRank.LongEdge.diagonal_step
#check FixedRank.LongEdge.geometric
#print axioms FixedRank.LongEdge.geometric
#check FixedRank.LongEdge.diagonal_cost
#print axioms FixedRank.LongEdge.diagonal_cost
#check FixedRank.LongEdge.deficit
#print axioms FixedRank.LongEdge.deficit
#check FixedRank.LongEdge.series_bound
#print axioms FixedRank.LongEdge.series_bound
#check FixedRank.LongEdge.log_tail
#print axioms FixedRank.LongEdge.log_tail
#check FixedRank.LongEdge.extension
#print axioms FixedRank.LongEdge.extension
#check FixedRank.LongEdge.ratio
#print axioms FixedRank.LongEdge.ratio
#check FixedRank.LongEdge.criterion
#print axioms FixedRank.LongEdge.criterion
#check FixedRank.LongEdge.target
#print axioms FixedRank.LongEdge.target
#check FixedRank.LongEdge.large_gap
#print axioms FixedRank.LongEdge.large_gap
#check FixedRank.LongEdge.dense
#print axioms FixedRank.LongEdge.dense
#check FixedRank.LongEdge.schur_dense
#print axioms FixedRank.LongEdge.schur_dense
#check FixedRank.LongEdge.bulk_escape
#print axioms FixedRank.LongEdge.bulk_escape

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`LongEdge).isPrefixOf mod.module then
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
  unless count == 12 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"LongEdge audit passed for {total} theorem declarations in {count} modules"
