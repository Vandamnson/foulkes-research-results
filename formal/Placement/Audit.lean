import Placement.Absorb
import Placement.Transverse
import Placement.StripLists
import Placement.Decompose
import Placement.Erase
import Placement.Functional
import Placement.Marked
import Placement.Base
import Placement.Tags
import Placement.Budget
import Placement.Collapse
import Placement.Fiber
import Placement.Group
import Placement.Saving
import Placement.Regroup
import Placement.Classes
import Placement.PacketBound
import Placement.Test
import Placement.PacketSaving
import Placement.PacketTotal
import Placement.Estimate
import Placement.Best
import Placement.Comparison
import Lean.Util.CollectAxioms
#check FixedRank.Placement.regroup
#print axioms FixedRank.Placement.regroup
#check FixedRank.Placement.fiber_sum
#print axioms FixedRank.Placement.fiber_sum
#check FixedRank.Placement.saving
#print axioms FixedRank.Placement.saving
#check FixedRank.Placement.packet_saving
#print axioms FixedRank.Placement.packet_saving
#check FixedRank.Placement.uniform_packet_bound
#print axioms FixedRank.Placement.uniform_packet_bound
#check FixedRank.Placement.peak_bound
#print axioms FixedRank.Placement.peak_bound
#check FixedRank.Placement.comparison
#print axioms FixedRank.Placement.comparison
#check FixedRank.Placement.relevant_saving
#print axioms FixedRank.Placement.relevant_saving

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Placement).isPrefixOf mod.module then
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
  logInfo m!"Placement audit passed for {total} theorem declarations in {count} modules"
