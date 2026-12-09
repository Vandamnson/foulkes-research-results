import EdgeEnergy.Arithmetic
import EdgeEnergy.Contraction
import EdgeEnergy.Cosine
import EdgeEnergy.Global
import EdgeEnergy.Lines
import EdgeEnergy.Joint
import Lean.Util.CollectAxioms
#check FixedRank.EdgeEnergy.sum_sq_closed
#print axioms FixedRank.EdgeEnergy.sum_sq_closed
#check FixedRank.EdgeEnergy.energy_lower
#print axioms FixedRank.EdgeEnergy.energy_lower
#check FixedRank.EdgeEnergy.energy_lower_pair
#print axioms FixedRank.EdgeEnergy.energy_lower_pair
#check FixedRank.EdgeEnergy.one_sub_cos_sub_le
#print axioms FixedRank.EdgeEnergy.one_sub_cos_sub_le
#check FixedRank.EdgeEnergy.lag_energy
#print axioms FixedRank.EdgeEnergy.lag_energy
#check FixedRank.EdgeEnergy.cosine_lower
#print axioms FixedRank.EdgeEnergy.cosine_lower
#check FixedRank.EdgeEnergy.cosine_upper
#print axioms FixedRank.EdgeEnergy.cosine_upper
#check FixedRank.EdgeEnergy.global_cosine_bound
#print axioms FixedRank.EdgeEnergy.global_cosine_bound
#check FixedRank.EdgeEnergy.contraction
#print axioms FixedRank.EdgeEnergy.contraction
#check FixedRank.EdgeEnergy.two_lines
#print axioms FixedRank.EdgeEnergy.two_lines
#check FixedRank.EdgeEnergy.loss_lower
#print axioms FixedRank.EdgeEnergy.loss_lower
#check FixedRank.EdgeEnergy.joint_loss
#print axioms FixedRank.EdgeEnergy.joint_loss
#check FixedRank.EdgeEnergy.joint_decay
#print axioms FixedRank.EdgeEnergy.joint_decay

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`EdgeEnergy).isPrefixOf mod.module then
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
  unless count == 6 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"EdgeEnergy audit passed for {total} theorem declarations in {count} modules"
