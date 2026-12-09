import EdgeProfile.Fourier
import EdgeProfile.IBP
import EdgeProfile.Split
import EdgeProfile.Zero
import EdgeProfile.Marginal
import EdgeProfile.Scale
import EdgeProfile.Main
import EdgeProfile.Uniform
import Lean.Util.CollectAxioms
#check FixedRank.EdgeProfile.second_moment
#print axioms FixedRank.EdgeProfile.second_moment
#check FixedRank.EdgeProfile.second_pos
#print axioms FixedRank.EdgeProfile.second_pos
#check FixedRank.EdgeProfile.gauss_sin_cos
#print axioms FixedRank.EdgeProfile.gauss_sin_cos
#check FixedRank.EdgeProfile.split
#print axioms FixedRank.EdgeProfile.split
#check FixedRank.EdgeProfile.contrast_lower
#print axioms FixedRank.EdgeProfile.contrast_lower
#check FixedRank.EdgeProfile.split_exp
#print axioms FixedRank.EdgeProfile.split_exp
#check FixedRank.EdgeProfile.plane
#print axioms FixedRank.EdgeProfile.plane
#check FixedRank.EdgeProfile.marginal
#print axioms FixedRank.EdgeProfile.marginal
#check FixedRank.EdgeProfile.plane_pos
#print axioms FixedRank.EdgeProfile.plane_pos
#check FixedRank.EdgeProfile.cos_integrable
#print axioms FixedRank.EdgeProfile.cos_integrable
#check FixedRank.EdgeProfile.cos_transform
#print axioms FixedRank.EdgeProfile.cos_transform
#check FixedRank.EdgeProfile.sine_transform
#print axioms FixedRank.EdgeProfile.sine_transform
#check FixedRank.EdgeProfile.sine_lower
#print axioms FixedRank.EdgeProfile.sine_lower
#check FixedRank.EdgeProfile.sine_pos
#print axioms FixedRank.EdgeProfile.sine_pos
#check FixedRank.EdgeProfile.slice
#print axioms FixedRank.EdgeProfile.slice
#check FixedRank.EdgeProfile.model_eq
#print axioms FixedRank.EdgeProfile.model_eq
#check FixedRank.EdgeProfile.model_lower
#print axioms FixedRank.EdgeProfile.model_lower
#check FixedRank.EdgeProfile.model_pos
#print axioms FixedRank.EdgeProfile.model_pos
#check FixedRank.EdgeProfile.contrast_upper
#print axioms FixedRank.EdgeProfile.contrast_upper
#check FixedRank.EdgeProfile.relative
#print axioms FixedRank.EdgeProfile.relative
#check FixedRank.EdgeProfile.total_eq
#print axioms FixedRank.EdgeProfile.total_eq
#check FixedRank.EdgeProfile.uniform
#print axioms FixedRank.EdgeProfile.uniform

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeProfile).isPrefixOf mod.module then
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
  unless count == 8 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"EdgeProfile audit passed for {total} theorem declarations in {count} modules"
