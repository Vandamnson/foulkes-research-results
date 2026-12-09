import ScaleWeyl.Threshold
import ScaleWeyl.Plane
import ScaleWeyl.Integration
import ScaleWeyl.Mass
import ScaleWeyl.Pair
import ScaleWeyl.Domination
import ScaleWeyl.Product
import ScaleWeyl.Roots
import ScaleWeyl.RealMass
import ScaleWeyl.Tail
import ScaleWeyl.Coordinates
import ScaleWeyl.Box
import ScaleWeyl.Centered
import ScaleWeyl.Envelope
import ScaleWeyl.Factors
import ScaleWeyl.Control
import ScaleWeyl.Discrepancy
import ScaleWeyl.Ordinary
import ScaleWeyl.Grouped
import ScaleWeyl.Dense
import ScaleWeyl.Escape
import Lean.Util.CollectAxioms
#check FixedRank.ScaleWeyl.pair_relative
#print axioms FixedRank.ScaleWeyl.pair_relative
#check FixedRank.ScaleWeyl.margin
#print axioms FixedRank.ScaleWeyl.margin
#check FixedRank.ScaleWeyl.relative
#print axioms FixedRank.ScaleWeyl.relative
#check FixedRank.ScaleWeyl.coords
#print axioms FixedRank.ScaleWeyl.coords
#check FixedRank.ScaleWeyl.tilt_error
#print axioms FixedRank.ScaleWeyl.tilt_error
#check FixedRank.ScaleWeyl.gaussian_error
#print axioms FixedRank.ScaleWeyl.gaussian_error
#check FixedRank.ScaleWeyl.coordinate
#print axioms FixedRank.ScaleWeyl.coordinate
#check FixedRank.ScaleWeyl.integrate
#print axioms FixedRank.ScaleWeyl.integrate
#check FixedRank.ScaleWeyl.tensor
#print axioms FixedRank.ScaleWeyl.tensor
#check FixedRank.ScaleWeyl.bound
#print axioms FixedRank.ScaleWeyl.bound
#check FixedRank.ScaleWeyl.interpolate
#print axioms FixedRank.ScaleWeyl.interpolate
#check FixedRank.ScaleWeyl.centered
#print axioms FixedRank.ScaleWeyl.centered
#check FixedRank.ScaleWeyl.base_pos
#print axioms FixedRank.ScaleWeyl.base_pos
#check FixedRank.ScaleWeyl.transverse
#print axioms FixedRank.ScaleWeyl.transverse
#check FixedRank.ScaleWeyl.at_one
#print axioms FixedRank.ScaleWeyl.at_one
#check FixedRank.ScaleWeyl.ordinary_root
#print axioms FixedRank.ScaleWeyl.ordinary_root
#check FixedRank.ScaleWeyl.product_bound
#print axioms FixedRank.ScaleWeyl.product_bound
#check FixedRank.ScaleWeyl.ready
#print axioms FixedRank.ScaleWeyl.ready
#check FixedRank.ScaleWeyl.base_threshold
#print axioms FixedRank.ScaleWeyl.base_threshold
#check FixedRank.ScaleWeyl.discrepancy
#print axioms FixedRank.ScaleWeyl.discrepancy
#check FixedRank.ScaleWeyl.mass_lower
#print axioms FixedRank.ScaleWeyl.mass_lower
#check FixedRank.ScaleWeyl.sign
#print axioms FixedRank.ScaleWeyl.sign
#check FixedRank.ScaleWeyl.ordinary
#print axioms FixedRank.ScaleWeyl.ordinary
#check FixedRank.ScaleWeyl.radial_factor
#print axioms FixedRank.ScaleWeyl.radial_factor
#check FixedRank.ScaleWeyl.radial_integrable
#print axioms FixedRank.ScaleWeyl.radial_integrable
#check FixedRank.ScaleWeyl.radial_integral
#print axioms FixedRank.ScaleWeyl.radial_integral
#check FixedRank.ScaleWeyl.radius_nonneg
#print axioms FixedRank.ScaleWeyl.radius_nonneg
#check FixedRank.ScaleWeyl.vertical_le
#print axioms FixedRank.ScaleWeyl.vertical_le
#check FixedRank.ScaleWeyl.exterior
#print axioms FixedRank.ScaleWeyl.exterior
#check FixedRank.ScaleWeyl.rate_pos
#print axioms FixedRank.ScaleWeyl.rate_pos
#check FixedRank.ScaleWeyl.domination
#print axioms FixedRank.ScaleWeyl.domination
#check FixedRank.ScaleWeyl.signed_le
#print axioms FixedRank.ScaleWeyl.signed_le
#check FixedRank.ScaleWeyl.real_upper
#print axioms FixedRank.ScaleWeyl.real_upper
#check FixedRank.ScaleWeyl.total_lower
#print axioms FixedRank.ScaleWeyl.total_lower
#check FixedRank.ScaleWeyl.tail
#print axioms FixedRank.ScaleWeyl.tail
#check FixedRank.ScaleWeyl.remove_tail
#print axioms FixedRank.ScaleWeyl.remove_tail
#check FixedRank.ScaleWeyl.box_lower
#print axioms FixedRank.ScaleWeyl.box_lower
#check FixedRank.ScaleWeyl.pair_bound
#print axioms FixedRank.ScaleWeyl.pair_bound
#check FixedRank.ScaleWeyl.grouped
#print axioms FixedRank.ScaleWeyl.grouped
#check FixedRank.ScaleWeyl.gap_scale
#print axioms FixedRank.ScaleWeyl.gap_scale
#check FixedRank.ScaleWeyl.square
#print axioms FixedRank.ScaleWeyl.square
#check FixedRank.ScaleWeyl.middle
#print axioms FixedRank.ScaleWeyl.middle
#check FixedRank.ScaleWeyl.dense
#print axioms FixedRank.ScaleWeyl.dense
#check FixedRank.ScaleWeyl.schur_dense
#print axioms FixedRank.ScaleWeyl.schur_dense
#check FixedRank.ScaleWeyl.bulk_escape
#print axioms FixedRank.ScaleWeyl.bulk_escape

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`ScaleWeyl).isPrefixOf mod.module then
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
  unless count == 21 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"ScaleWeyl audit passed for {total} theorem declarations in {count} modules"
