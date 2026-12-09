import Growth.Alphabet
import Growth.Compare
import Growth.Step
import Growth.Ratio
import Growth.Root
import Lean.Util.CollectAxioms
#check FixedRank.Growth.letters_volume
#print axioms FixedRank.Growth.letters_volume
#check FixedRank.Growth.H_volume
#print axioms FixedRank.Growth.H_volume
#check FixedRank.Growth.volume_exponential
#print axioms FixedRank.Growth.volume_exponential
#check FixedRank.Growth.inner_step
#print axioms FixedRank.Growth.inner_step
#check FixedRank.Growth.outer_step
#print axioms FixedRank.Growth.outer_step
#check FixedRank.Growth.ratio
#print axioms FixedRank.Growth.ratio
#check FixedRank.Growth.arbitrary_gain
#print axioms FixedRank.Growth.arbitrary_gain
#check FixedRank.Growth.root_gain
#print axioms FixedRank.Growth.root_gain

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Growth).isPrefixOf mod.module then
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
  unless count == 5 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Growth audit passed for {total} theorem declarations in {count} modules"
