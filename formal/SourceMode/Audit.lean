import SourceMode.Basic
import SourceMode.Concavity
import SourceMode.Mode
import SourceMode.Size
import SourceMode.Truncated
import SourceMode.Conditioning
import SourceMode.Prefix
import SourceMode.Extra
import Lean.Util.CollectAxioms
#check FixedRank.SourceMode.coeffs_lc
#print axioms FixedRank.SourceMode.coeffs_lc
#check FixedRank.SourceMode.coeffs_bounds
#print axioms FixedRank.SourceMode.coeffs_bounds
#check FixedRank.SourceMode.radius_spec
#print axioms FixedRank.SourceMode.radius_spec
#check FixedRank.SourceMode.conditioning
#print axioms FixedRank.SourceMode.conditioning
#check FixedRank.SourceMode.coefficient_upper
#print axioms FixedRank.SourceMode.coefficient_upper
#check FixedRank.SourceMode.extra_bound
#print axioms FixedRank.SourceMode.extra_bound

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`SourceMode).isPrefixOf mod.module then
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
  logInfo m!"Source audit passed for {total} theorem declarations in {count} modules"
