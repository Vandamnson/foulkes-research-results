import BoundedGain.Layers
import BoundedGain.Moments
import BoundedGain.Peak
import BoundedGain.Saving
import BoundedGain.Scalar
import BoundedGain.Short
import BoundedGain.Bulk
import Lean.Util.CollectAxioms
#check FixedRank.BoundedGain.count_upper
#print axioms FixedRank.BoundedGain.count_upper
#check FixedRank.BoundedGain.weighted_geom
#print axioms FixedRank.BoundedGain.weighted_geom
#check FixedRank.BoundedGain.small_line
#print axioms FixedRank.BoundedGain.small_line
#check FixedRank.BoundedGain.radius_lower
#print axioms FixedRank.BoundedGain.radius_lower
#check FixedRank.BoundedGain.near_one
#print axioms FixedRank.BoundedGain.near_one
#check FixedRank.BoundedGain.quadratic
#print axioms FixedRank.BoundedGain.quadratic
#check FixedRank.BoundedGain.saving
#print axioms FixedRank.BoundedGain.saving
#check FixedRank.BoundedGain.binomial
#print axioms FixedRank.BoundedGain.binomial
#check FixedRank.BoundedGain.marked
#print axioms FixedRank.BoundedGain.marked
#check FixedRank.BoundedGain.normalized
#print axioms FixedRank.BoundedGain.normalized
#check FixedRank.BoundedGain.first_three
#print axioms FixedRank.BoundedGain.first_three
#check FixedRank.BoundedGain.prefactor_bound
#print axioms FixedRank.BoundedGain.prefactor_bound
#check FixedRank.BoundedGain.peak
#print axioms FixedRank.BoundedGain.peak
#check FixedRank.BoundedGain.short
#print axioms FixedRank.BoundedGain.short
#check FixedRank.BoundedGain.bounded
#print axioms FixedRank.BoundedGain.bounded
#check FixedRank.BoundedGain.dense
#print axioms FixedRank.BoundedGain.dense
#check FixedRank.BoundedGain.schur_dense
#print axioms FixedRank.BoundedGain.schur_dense
#check FixedRank.BoundedGain.bulk
#print axioms FixedRank.BoundedGain.bulk

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`BoundedGain).isPrefixOf mod.module then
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
  logInfo m!"BoundedGain audit passed for {total} theorem declarations in {count} modules"
