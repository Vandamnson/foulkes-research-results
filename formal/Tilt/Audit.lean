import Tilt.Block
import Tilt.Brackets
import Tilt.Product
import Tilt.Gaussian
import Tilt.Mode
import ProfileGain.Product
import Matched.Slots
import Tilt.Lag
import Tilt.Scale
import Tilt.Real
import Tilt.Window
import ProfileGain.Factor
import Tilt.Weights
import Matched.Base
import Matched.Line
import ProfileGain.Lower
import Tilt.Condition
import Tilt.Odds
import ProfileGain.Gain
import Tilt.Decay
import Matched.Ratio
import Matched.Separation
import Matched.Sum
import Lean.Util.CollectAxioms
#check FixedRank.Tilt.G_step
#print axioms FixedRank.Tilt.G_step
#check FixedRank.Tilt.weight_sum
#print axioms FixedRank.Tilt.weight_sum
#check FixedRank.Tilt.deficit
#print axioms FixedRank.Tilt.deficit
#check FixedRank.Tilt.gaussian_bound
#print axioms FixedRank.Tilt.gaussian_bound
#check FixedRank.Tilt.window_variance
#print axioms FixedRank.Tilt.window_variance
#check FixedRank.Tilt.decay
#print axioms FixedRank.Tilt.decay
#check FixedRank.ProfileGain.ratio_exact
#print axioms FixedRank.ProfileGain.ratio_exact
#check FixedRank.ProfileGain.ratio_lower
#print axioms FixedRank.ProfileGain.ratio_lower
#check FixedRank.ProfileGain.profile_gain
#print axioms FixedRank.ProfileGain.profile_gain
#check FixedRank.ProfileGain.unit_separation
#print axioms FixedRank.ProfileGain.unit_separation
#check FixedRank.Matched.base_ratio
#print axioms FixedRank.Matched.base_ratio
#check FixedRank.Matched.line_ratio
#print axioms FixedRank.Matched.line_ratio
#check FixedRank.Matched.profile_ratio
#print axioms FixedRank.Matched.profile_ratio
#check FixedRank.Matched.matched_gain
#print axioms FixedRank.Matched.matched_gain
#check FixedRank.Matched.retained_gain
#print axioms FixedRank.Matched.retained_gain

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Tilt).isPrefixOf mod.module || (`ProfileGain).isPrefixOf mod.module || (`Matched).isPrefixOf mod.module then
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
  unless count == 23 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Tilt audit passed for {total} theorem declarations in {count} modules"
