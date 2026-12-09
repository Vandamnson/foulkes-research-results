import Decay.Box
import Decay.Chord
import Decay.Multiple
import Decay.Pair
import Decay.Scale
import Decay.Constants
import Decay.Single
import Decay.Uniform
import Lean.Util.CollectAxioms
#check FixedRank.Decay.pair_deficit
#print axioms FixedRank.Decay.pair_deficit
#check FixedRank.Decay.box_wave
#print axioms FixedRank.Decay.box_wave
#check FixedRank.Decay.letters_quadratic
#print axioms FixedRank.Decay.letters_quadratic
#check FixedRank.Decay.exists_multiple
#print axioms FixedRank.Decay.exists_multiple
#check FixedRank.Decay.wave_lower
#print axioms FixedRank.Decay.wave_lower
#check FixedRank.Decay.letter_deficit
#print axioms FixedRank.Decay.letter_deficit
#check FixedRank.Decay.ordinary_decay
#print axioms FixedRank.Decay.ordinary_decay
#check FixedRank.Decay.uniform_decay
#print axioms FixedRank.Decay.uniform_decay

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Decay).isPrefixOf mod.module then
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
  logInfo m!"Decay audit passed for {total} theorem declarations in {count} modules"
