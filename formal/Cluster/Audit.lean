import Cluster.Transform
import Cluster.Factors
import Cluster.Lower
import Cluster.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.Cluster.weight_pos
#print axioms FixedRank.Cluster.weight_pos
#check FixedRank.Cluster.wall_bound
#print axioms FixedRank.Cluster.wall_bound
#check FixedRank.Cluster.crossPerturb_bounds
#print axioms FixedRank.Cluster.crossPerturb_bounds
#check FixedRank.Cluster.controlled
#print axioms FixedRank.Cluster.controlled
#check FixedRank.Cluster.direction_bound
#print axioms FixedRank.Cluster.direction_bound
#check FixedRank.Cluster.spectrum_rates
#print axioms FixedRank.Cluster.spectrum_rates
#check FixedRank.Cluster.combine_main
#print axioms FixedRank.Cluster.combine_main
#check FixedRank.Cluster.average_principal
#print axioms FixedRank.Cluster.average_principal
#check FixedRank.Cluster.principal_error
#print axioms FixedRank.Cluster.principal_error
#check FixedRank.Cluster.surface_small
#print axioms FixedRank.Cluster.surface_small
#check FixedRank.Cluster.mainTerm_floor
#print axioms FixedRank.Cluster.mainTerm_floor
#check FixedRank.Cluster.value_eq
#print axioms FixedRank.Cluster.value_eq
#check FixedRank.Cluster.compare_values
#print axioms FixedRank.Cluster.compare_values
#check FixedRank.Cluster.principal_lower
#print axioms FixedRank.Cluster.principal_lower
#check FixedRank.Cluster.split_average
#print axioms FixedRank.Cluster.split_average
#check FixedRank.Cluster.source_upper
#print axioms FixedRank.Cluster.source_upper
#check FixedRank.Cluster.target_lower
#print axioms FixedRank.Cluster.target_lower

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Cluster).isPrefixOf mod.module then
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
  logInfo m!"Cluster audit passed for {total} theorem declarations in {count} modules"
