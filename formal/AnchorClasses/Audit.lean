import AnchorClasses.Slots
import AnchorClasses.Fibres
import AnchorClasses.Detect
import AnchorClasses.Joint
import AnchorClasses.Dimension
import AnchorClasses.Words
import Lean.Util.CollectAxioms
#check FixedRank.AnchorClasses.color_free
#print axioms FixedRank.AnchorClasses.color_free
#check FixedRank.AnchorClasses.size_eq
#print axioms FixedRank.AnchorClasses.size_eq
#check FixedRank.AnchorClasses.preserves
#print axioms FixedRank.AnchorClasses.preserves
#check FixedRank.AnchorClasses.induced
#print axioms FixedRank.AnchorClasses.induced
#check FixedRank.AnchorClasses.identity_index
#print axioms FixedRank.AnchorClasses.identity_index
#check FixedRank.AnchorClasses.unique
#print axioms FixedRank.AnchorClasses.unique
#check FixedRank.AnchorClasses.survives_of_acts
#print axioms FixedRank.AnchorClasses.survives_of_acts
#check FixedRank.AnchorClasses.mem_fibre
#print axioms FixedRank.AnchorClasses.mem_fibre
#check FixedRank.AnchorClasses.fibre_pos
#print axioms FixedRank.AnchorClasses.fibre_pos
#check FixedRank.AnchorClasses.collect
#print axioms FixedRank.AnchorClasses.collect
#check FixedRank.AnchorClasses.rep_ok
#print axioms FixedRank.AnchorClasses.rep_ok
#check FixedRank.AnchorClasses.delta_ne
#print axioms FixedRank.AnchorClasses.delta_ne
#check FixedRank.AnchorClasses.delta_zero
#print axioms FixedRank.AnchorClasses.delta_zero
#check FixedRank.AnchorClasses.probe_live
#print axioms FixedRank.AnchorClasses.probe_live
#check FixedRank.AnchorClasses.detect
#print axioms FixedRank.AnchorClasses.detect
#check FixedRank.AnchorClasses.path_id
#print axioms FixedRank.AnchorClasses.path_id
#check FixedRank.AnchorClasses.joint_paths
#print axioms FixedRank.AnchorClasses.joint_paths
#check FixedRank.AnchorClasses.tests_card
#print axioms FixedRank.AnchorClasses.tests_card
#check FixedRank.AnchorClasses.dim_bound
#print axioms FixedRank.AnchorClasses.dim_bound
#check FixedRank.AnchorClasses.ordered_bound
#print axioms FixedRank.AnchorClasses.ordered_bound

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`AnchorClasses).isPrefixOf mod.module then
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
  logInfo m!"AnchorClasses audit passed for {total} theorem declarations in {count} modules"
