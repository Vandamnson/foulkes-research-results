import Concentration.Box
import Concentration.Character
import Concentration.Shrink
import Concentration.TiltLine
import Concentration.Binary
import Concentration.Enumerate
import Concentration.Fibers
import Concentration.Large
import Concentration.Marked
import Concentration.Origin
import Concentration.Zero
import Concentration.Pad
import Concentration.Profile
import Concentration.Factors
import Concentration.ProfileWeight
import Concentration.Bounds
import Concentration.Gain
import Concentration.Monomials
import Concentration.Retain
import Concentration.BetaBounds
import Concentration.Restriction
import Concentration.Error
import Concentration.Events
import Concentration.Transport
import Concentration.Cut
import Concentration.Compare
import Concentration.Lines
import Concentration.Mass
import Concentration.Transfer
import Concentration.LineMass
import Concentration.Plethysm
import Concentration.Asymptotic
import Lean.Util.CollectAxioms
#check FixedRank.Concentration.charSum_alphabet
#print axioms FixedRank.Concentration.charSum_alphabet
#check FixedRank.Concentration.profile_sum
#print axioms FixedRank.Concentration.profile_sum
#check FixedRank.Concentration.retained_any
#print axioms FixedRank.Concentration.retained_any
#check FixedRank.Concentration.tilt_marked
#print axioms FixedRank.Concentration.tilt_marked
#check FixedRank.Concentration.profile_weight_gain
#print axioms FixedRank.Concentration.profile_weight_gain
#check FixedRank.Concentration.compare_good
#print axioms FixedRank.Concentration.compare_good
#check FixedRank.Concentration.character_transfer
#print axioms FixedRank.Concentration.character_transfer
#check FixedRank.Concentration.errors_eventually
#print axioms FixedRank.Concentration.errors_eventually
#check FixedRank.Concentration.ordinary_character_transfer
#print axioms FixedRank.Concentration.ordinary_character_transfer
#check FixedRank.Concentration.ordinary_retained_eventually
#print axioms FixedRank.Concentration.ordinary_retained_eventually
#check FixedRank.Concentration.ordinary_character_gain
#print axioms FixedRank.Concentration.ordinary_character_gain
#check FixedRank.Concentration.letterWeight_equiv
#print axioms FixedRank.Concentration.letterWeight_equiv
#check FixedRank.Concentration.charSum_restrict
#print axioms FixedRank.Concentration.charSum_restrict
#check FixedRank.Concentration.geometric_tail
#print axioms FixedRank.Concentration.geometric_tail

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Concentration).isPrefixOf mod.module then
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
  unless count == 32 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Concentration audit passed for {total} theorem declarations in {count} modules"
