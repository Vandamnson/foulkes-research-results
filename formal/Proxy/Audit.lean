import Proxy.Majorant
import Proxy.Frequency
import Proxy.Floor
import Proxy.Kernel
import Proxy.Factor
import Proxy.Support
import Proxy.Transform
import Proxy.Error
import Proxy.Relative
import Proxy.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.Proxy.double_gaussian_sum
#print axioms FixedRank.Proxy.double_gaussian_sum
#check FixedRank.Proxy.average_majorant
#print axioms FixedRank.Proxy.average_majorant
#check FixedRank.Proxy.wall_expansion
#print axioms FixedRank.Proxy.wall_expansion
#check FixedRank.Proxy.kernel_extract
#print axioms FixedRank.Proxy.kernel_extract
#check FixedRank.Proxy.gaussian_transform
#print axioms FixedRank.Proxy.gaussian_transform
#check FixedRank.Proxy.deviation_bound
#print axioms FixedRank.Proxy.deviation_bound
#check FixedRank.Proxy.ordinary_transform
#print axioms FixedRank.Proxy.ordinary_transform
#check FixedRank.Proxy.floor_factor
#print axioms FixedRank.Proxy.floor_factor
#check FixedRank.Proxy.ordinary_error
#print axioms FixedRank.Proxy.ordinary_error
#check FixedRank.Proxy.ordinary_relative
#print axioms FixedRank.Proxy.ordinary_relative
#check FixedRank.Proxy.window_relative
#print axioms FixedRank.Proxy.window_relative
#check FixedRank.Proxy.compare_window
#print axioms FixedRank.Proxy.compare_window

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Proxy).isPrefixOf mod.module then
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
  unless count == 10 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Proxy audit passed for {total} theorem declarations in {count} modules"
