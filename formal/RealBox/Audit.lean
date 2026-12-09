import RealBox.Cube
import RealBox.Tail
import RealBox.Gaussian
import RealBox.Estimate
import RealBox.Lower
import RealBox.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.RealBox.tail_bound
#print axioms FixedRank.RealBox.tail_bound
#check FixedRank.RealBox.cube_measurable
#print axioms FixedRank.RealBox.cube_measurable
#check FixedRank.RealBox.full
#print axioms FixedRank.RealBox.full
#check FixedRank.RealBox.inside
#print axioms FixedRank.RealBox.inside
#check FixedRank.RealBox.outside
#print axioms FixedRank.RealBox.outside
#check FixedRank.RealBox.line_integrable
#print axioms FixedRank.RealBox.line_integrable
#check FixedRank.RealBox.line_integral
#print axioms FixedRank.RealBox.line_integral
#check FixedRank.RealBox.factor
#print axioms FixedRank.RealBox.factor
#check FixedRank.RealBox.gaussian_integrable
#print axioms FixedRank.RealBox.gaussian_integrable
#check FixedRank.RealBox.gaussian_integral
#print axioms FixedRank.RealBox.gaussian_integral
#check FixedRank.RealBox.energy_nonneg
#print axioms FixedRank.RealBox.energy_nonneg
#check FixedRank.RealBox.middle_le
#print axioms FixedRank.RealBox.middle_le
#check FixedRank.RealBox.outside_energy
#print axioms FixedRank.RealBox.outside_energy
#check FixedRank.RealBox.upper
#print axioms FixedRank.RealBox.upper
#check FixedRank.RealBox.absorb
#print axioms FixedRank.RealBox.absorb
#check FixedRank.RealBox.domination
#print axioms FixedRank.RealBox.domination
#check FixedRank.RealBox.signed_le
#print axioms FixedRank.RealBox.signed_le
#check FixedRank.RealBox.total_lower
#print axioms FixedRank.RealBox.total_lower
#check FixedRank.RealBox.tail
#print axioms FixedRank.RealBox.tail
#check FixedRank.RealBox.subtract_tail
#print axioms FixedRank.RealBox.subtract_tail
#check FixedRank.RealBox.lower
#print axioms FixedRank.RealBox.lower
#check FixedRank.RealBox.grouped_compare
#print axioms FixedRank.RealBox.grouped_compare
#check FixedRank.RealBox.schur_grouped
#print axioms FixedRank.RealBox.schur_grouped

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`RealBox).isPrefixOf mod.module then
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
  logInfo m!"RealBox audit passed for {total} theorem declarations in {count} modules"
