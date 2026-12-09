import Allocation.Blocks
import Allocation.Positive
import Capture.Payment
import Capture.SmallCode
import Capture.Cutoff
import Capture.LogBound
import Capture.Variance
import Allocation.ProdBlock
import Allocation.Trivial
import Allocation.Evaluate
import Capture.VarianceFailure
import Allocation.Character
import Allocation.Peak
import Allocation.Degree
import Allocation.Extras
import Allocation.Refinement
import Allocation.Detach
import Allocation.LinearPair
import Allocation.SplitLinear
import Capture.Pairs
import Allocation.LowTags
import Allocation.Relabel
import Allocation.Reserve
import Capture.Gain
import Allocation.Move
import Capture.Profile
import Allocation.Cost
import Allocation.Recover
import Allocation.Size
import Capture.Realize
import Allocation.Assignment
import Capture.Targets
import Capture.Count
import Capture.Polynomial
import Capture.Separation
import Capture.Inject
import Capture.Bound
import Capture.Short
import Capture.Eventual
import Lean.Util.CollectAxioms
#check FixedRank.Allocation.assign
#print axioms FixedRank.Allocation.assign
#check FixedRank.Capture.targets_le
#print axioms FixedRank.Capture.targets_le
#check FixedRank.Capture.assigned_sum
#print axioms FixedRank.Capture.assigned_sum
#check FixedRank.Capture.bound
#print axioms FixedRank.Capture.bound
#check FixedRank.Capture.short_comparison
#print axioms FixedRank.Capture.short_comparison
#check FixedRank.Capture.short_eventually
#print axioms FixedRank.Capture.short_eventually
#check FixedRank.Capture.schur_short_eventually
#print axioms FixedRank.Capture.schur_short_eventually
#check FixedRank.BulkCheck.Saddle.variance_lower
#print axioms FixedRank.BulkCheck.Saddle.variance_lower
#check FixedRank.BulkCheck.no_uniform_variance
#print axioms FixedRank.BulkCheck.no_uniform_variance
#check FixedRank.BulkCheck.choose_cutoff
#print axioms FixedRank.BulkCheck.choose_cutoff

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Allocation).isPrefixOf mod.module || (`Capture).isPrefixOf mod.module then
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
  unless count == 39 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Capture audit passed for {total} theorem declarations in {count} modules"
