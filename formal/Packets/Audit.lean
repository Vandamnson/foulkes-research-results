import Packets.Divide
import Packets.Transfer
import Lean.Util.CollectAxioms
#check FixedRank.Packets.packets
#print axioms FixedRank.Packets.packets
#check FixedRank.Packets.ofColumns_anti
#print axioms FixedRank.Packets.ofColumns_anti
#check FixedRank.Packets.columns_ofColumns
#print axioms FixedRank.Packets.columns_ofColumns
#check FixedRank.Packets.ofColumns_columns
#print axioms FixedRank.Packets.ofColumns_columns
#check FixedRank.Packets.ofColumns_mass
#print axioms FixedRank.Packets.ofColumns_mass
#check FixedRank.Packets.columns_mass
#print axioms FixedRank.Packets.columns_mass
#check FixedRank.Packets.transfer
#print axioms FixedRank.Packets.transfer
#check FixedRank.Packets.transfer_columns
#print axioms FixedRank.Packets.transfer_columns

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Packets).isPrefixOf mod.module then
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
  unless count == 2 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Packets audit passed for {total} theorem declarations in {count} modules"
