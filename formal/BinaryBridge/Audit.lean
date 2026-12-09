import BinaryBridge.Path
import BinaryBridge.Interpolation
import BinaryBridge.Edges
import BinaryBridge.Tower
import BinaryBridge.Leading
import BinaryBridge.Ratio
import BinaryBridge.Separate
import Lean.Util.CollectAxioms
#check FixedRank.BinaryBridge.height_add
#print axioms FixedRank.BinaryBridge.height_add
#check FixedRank.BinaryBridge.height_head
#print axioms FixedRank.BinaryBridge.height_head
#check FixedRank.BinaryBridge.runs_add
#print axioms FixedRank.BinaryBridge.runs_add
#check FixedRank.BinaryBridge.runs_buffer
#print axioms FixedRank.BinaryBridge.runs_buffer
#check FixedRank.BinaryBridge.rotate_up
#print axioms FixedRank.BinaryBridge.rotate_up
#check FixedRank.BinaryBridge.buffered_path
#print axioms FixedRank.BinaryBridge.buffered_path
#check FixedRank.BinaryBridge.entry_injective
#print axioms FixedRank.BinaryBridge.entry_injective
#check FixedRank.BinaryBridge.runs_cap
#print axioms FixedRank.BinaryBridge.runs_cap
#check FixedRank.BinaryBridge.encode_path
#print axioms FixedRank.BinaryBridge.encode_path
#check FixedRank.BinaryBridge.path_count
#print axioms FixedRank.BinaryBridge.path_count
#check FixedRank.BinaryBridge.digits_inj
#print axioms FixedRank.BinaryBridge.digits_inj
#check FixedRank.BinaryBridge.links_count
#print axioms FixedRank.BinaryBridge.links_count
#check FixedRank.BinaryBridge.cost_links
#print axioms FixedRank.BinaryBridge.cost_links
#check FixedRank.BinaryBridge.pair_path
#print axioms FixedRank.BinaryBridge.pair_path
#check FixedRank.BinaryBridge.edge_degree
#print axioms FixedRank.BinaryBridge.edge_degree
#check FixedRank.BinaryBridge.separated
#print axioms FixedRank.BinaryBridge.separated
#check FixedRank.BinaryBridge.path_polynomials
#print axioms FixedRank.BinaryBridge.path_polynomials
#check FixedRank.BinaryBridge.step_test
#print axioms FixedRank.BinaryBridge.step_test
#check FixedRank.BinaryBridge.expand
#print axioms FixedRank.BinaryBridge.expand
#check FixedRank.BinaryBridge.interpolate
#print axioms FixedRank.BinaryBridge.interpolate
#check FixedRank.BinaryBridge.count_exclusions
#print axioms FixedRank.BinaryBridge.count_exclusions
#check FixedRank.BinaryBridge.tower
#print axioms FixedRank.BinaryBridge.tower
#check FixedRank.BinaryBridge.index_inj
#print axioms FixedRank.BinaryBridge.index_inj
#check FixedRank.BinaryBridge.index_last
#print axioms FixedRank.BinaryBridge.index_last
#check FixedRank.BinaryBridge.index_early
#print axioms FixedRank.BinaryBridge.index_early
#check FixedRank.BinaryBridge.lower_ne
#print axioms FixedRank.BinaryBridge.lower_ne
#check FixedRank.BinaryBridge.cross
#print axioms FixedRank.BinaryBridge.cross
#check FixedRank.BinaryBridge.chain
#print axioms FixedRank.BinaryBridge.chain
#check FixedRank.BinaryBridge.cleared
#print axioms FixedRank.BinaryBridge.cleared
#check FixedRank.BinaryBridge.points_inj
#print axioms FixedRank.BinaryBridge.points_inj
#check FixedRank.BinaryBridge.eval_edges
#print axioms FixedRank.BinaryBridge.eval_edges
#check FixedRank.BinaryBridge.point_range
#print axioms FixedRank.BinaryBridge.point_range
#check FixedRank.BinaryBridge.tested_paths
#print axioms FixedRank.BinaryBridge.tested_paths

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BinaryBridge).isPrefixOf mod.module then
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
  unless count == 7 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"BinaryBridge audit passed for {total} theorem declarations in {count} modules"
