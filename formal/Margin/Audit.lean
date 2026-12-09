import Margin.Lines
import Margin.Uniform
import Margin.Ternary
import Lean.Util.CollectAxioms
#check FixedRank.Margin.rate_pos
#print axioms FixedRank.Margin.rate_pos
#check FixedRank.Margin.rate_le
#print axioms FixedRank.Margin.rate_le
#check FixedRank.Margin.line
#print axioms FixedRank.Margin.line
#check FixedRank.Margin.base_line
#print axioms FixedRank.Margin.base_line
#check FixedRank.Margin.change_length
#print axioms FixedRank.Margin.change_length
#check FixedRank.Margin.lines
#print axioms FixedRank.Margin.lines
#check FixedRank.Margin.short_cost
#print axioms FixedRank.Margin.short_cost
#check FixedRank.Margin.uniform
#print axioms FixedRank.Margin.uniform
#check FixedRank.Margin.ternary
#print axioms FixedRank.Margin.ternary

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Margin).isPrefixOf mod.module then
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
  unless count == 3 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Margin audit passed for {total} theorem declarations in {count} modules"
