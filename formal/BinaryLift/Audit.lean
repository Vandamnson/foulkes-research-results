import BinaryLift.Basic
import BinaryLift.Lists
import BinaryLift.Orbit
import BinaryLift.Tests
import BinaryLift.Paths
import BinaryLift.Assemble
import BinaryLift.Bound
import Lean.Util.CollectAxioms
#check FixedRank.BinaryLift.unit
#print axioms FixedRank.BinaryLift.unit
#check FixedRank.BinaryLift.Lift.mul
#print axioms FixedRank.BinaryLift.Lift.mul
#check FixedRank.BinaryLift.Lift.pow
#print axioms FixedRank.BinaryLift.Lift.pow
#check FixedRank.BinaryLift.product
#print axioms FixedRank.BinaryLift.product
#check FixedRank.BinaryLift.single
#print axioms FixedRank.BinaryLift.single
#check FixedRank.BinaryLift.difference
#print axioms FixedRank.BinaryLift.difference
#check FixedRank.BinaryLift.counts_cons
#print axioms FixedRank.BinaryLift.counts_cons
#check FixedRank.BinaryLift.counts_sum
#print axioms FixedRank.BinaryLift.counts_sum
#check FixedRank.BinaryLift.ends_cons
#print axioms FixedRank.BinaryLift.ends_cons
#check FixedRank.BinaryLift.ends_sum
#print axioms FixedRank.BinaryLift.ends_sum
#check FixedRank.BinaryLift.singles
#print axioms FixedRank.BinaryLift.singles
#check FixedRank.BinaryLift.pairs
#print axioms FixedRank.BinaryLift.pairs
#check FixedRank.BinaryLift.squareProduct
#print axioms FixedRank.BinaryLift.squareProduct
#check FixedRank.BinaryLift.selector
#print axioms FixedRank.BinaryLift.selector
#check FixedRank.BinaryLift.window_eq
#print axioms FixedRank.BinaryLift.window_eq
#check FixedRank.BinaryLift.num_lift
#print axioms FixedRank.BinaryLift.num_lift
#check FixedRank.BinaryLift.den_lift
#print axioms FixedRank.BinaryLift.den_lift
#check FixedRank.BinaryLift.probe_lift
#print axioms FixedRank.BinaryLift.probe_lift
#check FixedRank.BinaryLift.label_of_lt
#print axioms FixedRank.BinaryLift.label_of_lt
#check FixedRank.BinaryLift.label_count
#print axioms FixedRank.BinaryLift.label_count
#check FixedRank.BinaryLift.path_degrees
#print axioms FixedRank.BinaryLift.path_degrees
#check FixedRank.BinaryLift.path_size
#print axioms FixedRank.BinaryLift.path_size
#check FixedRank.BinaryLift.path_lift
#print axioms FixedRank.BinaryLift.path_lift
#check FixedRank.BinaryLift.sym_high
#print axioms FixedRank.BinaryLift.sym_high
#check FixedRank.BinaryLift.uniform_grid
#print axioms FixedRank.BinaryLift.uniform_grid
#check FixedRank.BinaryLift.orbit
#print axioms FixedRank.BinaryLift.orbit
#check FixedRank.BinaryLift.area
#print axioms FixedRank.BinaryLift.area
#check FixedRank.BinaryLift.assembled_degrees
#print axioms FixedRank.BinaryLift.assembled_degrees
#check FixedRank.BinaryLift.assembled_shape
#print axioms FixedRank.BinaryLift.assembled_shape
#check FixedRank.BinaryLift.assemble
#print axioms FixedRank.BinaryLift.assemble
#check FixedRank.BinaryLift.realized_bound
#print axioms FixedRank.BinaryLift.realized_bound
#check FixedRank.BinaryLift.coefficient_bound
#print axioms FixedRank.BinaryLift.coefficient_bound
#check FixedRank.BinaryLift.binary_target
#print axioms FixedRank.BinaryLift.binary_target

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BinaryLift).isPrefixOf mod.module then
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
  logInfo m!"BinaryLift audit passed for {total} theorem declarations in {count} modules"
