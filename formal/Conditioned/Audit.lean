import Conditioned.Cells
import Conditioned.ComplexChar
import Conditioned.Contract
import Conditioned.Recurrence
import Conditioned.Normalize
import Conditioned.SignRatio
import Conditioned.Shift
import Conditioned.Calibration
import Conditioned.Relabel
import Conditioned.Tilted
import Conditioned.Count
import Conditioned.Reindex
import Conditioned.Joint
import Conditioned.Integral
import Conditioned.Symmetry
import Lean.Util.CollectAxioms
#check FixedRank.Conditioned.exists_shape_radii
#print axioms FixedRank.Conditioned.exists_shape_radii
#check FixedRank.Conditioned.mean_product
#print axioms FixedRank.Conditioned.mean_product
#check FixedRank.Conditioned.count_slice_eq
#print axioms FixedRank.Conditioned.count_slice_eq
#check FixedRank.Conditioned.count_mass_pos
#print axioms FixedRank.Conditioned.count_mass_pos
#check FixedRank.Conditioned.joint_integral
#print axioms FixedRank.Conditioned.joint_integral
#check FixedRank.Conditioned.normalized_joint
#print axioms FixedRank.Conditioned.normalized_joint
#check FixedRank.Conditioned.joint_compare
#print axioms FixedRank.Conditioned.joint_compare
#check FixedRank.Conditioned.shifted_signed
#print axioms FixedRank.Conditioned.shifted_signed
#check FixedRank.Conditioned.signed_correction
#print axioms FixedRank.Conditioned.signed_correction
#check FixedRank.Conditioned.joint_correction
#print axioms FixedRank.Conditioned.joint_correction

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Conditioned).isPrefixOf mod.module then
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
  unless count == 15 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Conditioned audit passed for {total} theorem declarations in {count} modules"
