import TailScale.Absorb
import TailScale.Balance
import TailScale.Growth
import TailScale.Select
import TailScale.Budget
import TailScale.TotalCost
import Lean.Util.CollectAxioms
#check FixedRank.TailScale.absorb_square
#print axioms FixedRank.TailScale.absorb_square
#check FixedRank.TailScale.bit_rate
#print axioms FixedRank.TailScale.bit_rate
#check FixedRank.TailScale.dominates
#print axioms FixedRank.TailScale.dominates
#check FixedRank.TailScale.size_pos
#print axioms FixedRank.TailScale.size_pos
#check FixedRank.TailScale.side_step
#print axioms FixedRank.TailScale.side_step
#check FixedRank.TailScale.size_step
#print axioms FixedRank.TailScale.size_step
#check FixedRank.TailScale.balance
#print axioms FixedRank.TailScale.balance
#check FixedRank.TailScale.rate
#print axioms FixedRank.TailScale.rate
#check FixedRank.TailScale.volume_cast
#print axioms FixedRank.TailScale.volume_cast
#check FixedRank.TailScale.budget
#print axioms FixedRank.TailScale.budget
#check FixedRank.TailScale.small_scale
#print axioms FixedRank.TailScale.small_scale
#check FixedRank.TailScale.two_factor_bound
#print axioms FixedRank.TailScale.two_factor_bound
#check FixedRank.TailScale.growth
#print axioms FixedRank.TailScale.growth
#check FixedRank.TailScale.tune_pos
#print axioms FixedRank.TailScale.tune_pos
#check FixedRank.TailScale.round_up
#print axioms FixedRank.TailScale.round_up
#check FixedRank.TailScale.tune_price
#print axioms FixedRank.TailScale.tune_price
#check FixedRank.TailScale.tune_size
#print axioms FixedRank.TailScale.tune_size
#check FixedRank.TailScale.sum_cost
#print axioms FixedRank.TailScale.sum_cost
#check FixedRank.TailScale.total_cost
#print axioms FixedRank.TailScale.total_cost

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TailScale).isPrefixOf mod.module then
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
  logInfo m!"TailScale audit passed for {total} theorem declarations in {count} modules"
