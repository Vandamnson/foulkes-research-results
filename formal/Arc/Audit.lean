import Cross.First
import Cross.Strips
import Cross.Vertical
import Cross.Monomial
import Cross.Slice
import Cross.Vander
import Arc.Bernoulli
import Arc.Fourier
import Bulk.Box
import Bulk.Off
import Cross.Weak
import Cross.Subsets
import Cross.Profile
import Cross.Rect
import Cross.Raw
import Arc.Sup
import Arc.Truncate
import Bulk.Line
import Cross.Commute
import Cross.Unsigned
import Cross.Peel
import Arc.Center
import Bulk.Rates
import Cross.Nonnegative
import Cross.Head
import Bulk.Family
import Bulk.Harmonic
import Bulk.Third
import Bulk.Upper
import Cross.Double
import Bulk.Count
import Bulk.Normalized
import Cross.Extract
import Cross.Formula
import Cross.Reciprocal
import Cross.Equal
import Cross.Signed
import Cross.Reflection
import Arc.Bridge
import Arc.Phase
import Lean.Util.CollectAxioms
#check FixedRank.Cross.peel
#print axioms FixedRank.Cross.peel
#check FixedRank.Cross.raw_nonneg
#print axioms FixedRank.Cross.raw_nonneg
#check FixedRank.Cross.corrected_reverse
#print axioms FixedRank.Cross.corrected_reverse
#check FixedRank.Cross.corrected_zero
#print axioms FixedRank.Cross.corrected_zero
#check FixedRank.Cross.schur_gap_pos_row
#print axioms FixedRank.Cross.schur_gap_pos_row
#check FixedRank.Arc.extract
#print axioms FixedRank.Arc.extract
#check FixedRank.Arc.integral_gap
#print axioms FixedRank.Arc.integral_gap
#check FixedRank.Arc.gain_iff
#print axioms FixedRank.Arc.gain_iff
#check FixedRank.Arc.product_bound
#print axioms FixedRank.Arc.product_bound
#check FixedRank.Arc.centered_real
#print axioms FixedRank.Arc.centered_real
#check FixedRank.Arc.coefficient_bound
#print axioms FixedRank.Arc.coefficient_bound
#check FixedRank.BulkCheck.rates
#print axioms FixedRank.BulkCheck.rates
#check FixedRank.BulkCheck.Saddle.repaired
#print axioms FixedRank.BulkCheck.Saddle.repaired
#check FixedRank.BulkCheck.third_lower
#print axioms FixedRank.BulkCheck.third_lower
#check FixedRank.BulkCheck.transverse_upper
#print axioms FixedRank.BulkCheck.transverse_upper
#check FixedRank.BulkCheck.line_floor
#print axioms FixedRank.BulkCheck.line_floor
#check FixedRank.BulkCheck.normalized_variance
#print axioms FixedRank.BulkCheck.normalized_variance
#check FixedRank.BulkCheck.Saddle.variance_upper
#print axioms FixedRank.BulkCheck.Saddle.variance_upper

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Cross).isPrefixOf mod.module || (`Arc).isPrefixOf mod.module || (`Bulk).isPrefixOf mod.module then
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
  unless count == 40 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Arc audit passed for {total} theorem declarations in {count} modules"
