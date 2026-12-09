import Separator.Balance
import Separator.Generic
import Separator.Labels
import Separator.Rotate
import Separator.Open
import Separator.Isolate
import Separator.Occurrence
import Lean.Util.CollectAxioms
#check FixedRank.Radial.Words.bracket_nonzero
#print axioms FixedRank.Radial.Words.bracket_nonzero
#check FixedRank.Radial.Words.exists_generic
#print axioms FixedRank.Radial.Words.exists_generic
#check FixedRank.Radial.Words.separator_labels
#print axioms FixedRank.Radial.Words.separator_labels
#check FixedRank.Radial.Words.rotate_fill
#print axioms FixedRank.Radial.Words.rotate_fill
#check FixedRank.Radial.Words.generic_good
#print axioms FixedRank.Radial.Words.generic_good
#check FixedRank.Radial.Words.generic_separates
#print axioms FixedRank.Radial.Words.generic_separates
#check FixedRank.Radial.Words.isolate
#print axioms FixedRank.Radial.Words.isolate
#check FixedRank.Radial.Words.fill_columns
#print axioms FixedRank.Radial.Words.fill_columns
#check FixedRank.Radial.Words.fixed_support
#print axioms FixedRank.Radial.Words.fixed_support
#check FixedRank.Radial.Words.outer_support
#print axioms FixedRank.Radial.Words.outer_support

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Separator).isPrefixOf mod.module then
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
  unless count == 7 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Separator audit passed for {total} theorem declarations in {count} modules"
