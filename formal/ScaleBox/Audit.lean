import ScaleBox.Cubic
import ScaleBox.Gap
import ScaleBox.Rectangle
import ScaleBox.Select
import ScaleBox.Approximation
import ScaleBox.Loss
import ScaleBox.Upper
import ScaleBox.Coercive
import ScaleBox.Profile
import Lean.Util.CollectAxioms
#check FixedRank.ScaleBox.line
#print axioms FixedRank.ScaleBox.line
#check FixedRank.ScaleBox.rectangle
#print axioms FixedRank.ScaleBox.rectangle
#check FixedRank.ScaleBox.select
#print axioms FixedRank.ScaleBox.select
#check FixedRank.ScaleBox.clip
#print axioms FixedRank.ScaleBox.clip
#check FixedRank.ScaleBox.restrict
#print axioms FixedRank.ScaleBox.restrict
#check FixedRank.ScaleBox.lower
#print axioms FixedRank.ScaleBox.lower
#check FixedRank.ScaleBox.joint_decay
#print axioms FixedRank.ScaleBox.joint_decay
#check FixedRank.ScaleBox.span_nonneg
#print axioms FixedRank.ScaleBox.span_nonneg
#check FixedRank.ScaleBox.cube_add
#print axioms FixedRank.ScaleBox.cube_add
#check FixedRank.ScaleBox.angle_bound
#print axioms FixedRank.ScaleBox.angle_bound
#check FixedRank.ScaleBox.cell
#print axioms FixedRank.ScaleBox.cell
#check FixedRank.ScaleBox.cubic_sum
#print axioms FixedRank.ScaleBox.cubic_sum
#check FixedRank.ScaleBox.triangle
#print axioms FixedRank.ScaleBox.triangle
#check FixedRank.ScaleBox.approximation
#print axioms FixedRank.ScaleBox.approximation
#check FixedRank.ScaleBox.loss_le_quad
#print axioms FixedRank.ScaleBox.loss_le_quad
#check FixedRank.ScaleBox.quad_scale
#print axioms FixedRank.ScaleBox.quad_scale
#check FixedRank.ScaleBox.coercive
#print axioms FixedRank.ScaleBox.coercive
#check FixedRank.ScaleBox.mixed
#print axioms FixedRank.ScaleBox.mixed
#check FixedRank.ScaleBox.upper
#print axioms FixedRank.ScaleBox.upper
#check FixedRank.ScaleBox.gap
#print axioms FixedRank.ScaleBox.gap
#check FixedRank.ScaleBox.width_upper
#print axioms FixedRank.ScaleBox.width_upper
#check FixedRank.ScaleBox.contrast_bounds
#print axioms FixedRank.ScaleBox.contrast_bounds
#check FixedRank.ScaleBox.profile
#print axioms FixedRank.ScaleBox.profile

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`ScaleBox).isPrefixOf mod.module then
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
  unless count == 9 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"ScaleBox audit passed for {total} theorem declarations in {count} modules"
