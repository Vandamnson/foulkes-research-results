import Semigroup.Product
import Semigroup.Highest
import Lean.Util.CollectAxioms
#check FixedRank.Radial.Words.encode_coeff
#print axioms FixedRank.Radial.Words.encode_coeff
#check FixedRank.Radial.Words.encode_ne_zero
#print axioms FixedRank.Radial.Words.encode_ne_zero
#check FixedRank.Radial.Words.pack_cut
#print axioms FixedRank.Radial.Words.pack_cut
#check FixedRank.Radial.Words.E_tensorGrid
#print axioms FixedRank.Radial.Words.E_tensorGrid
#check FixedRank.Radial.Words.symGrid_mem
#print axioms FixedRank.Radial.Words.symGrid_mem
#check FixedRank.Radial.Words.E_symGrid
#print axioms FixedRank.Radial.Words.E_symGrid
#check FixedRank.Radial.Words.encode_tensorGrid
#print axioms FixedRank.Radial.Words.encode_tensorGrid
#check FixedRank.Radial.Words.encode_symGrid
#print axioms FixedRank.Radial.Words.encode_symGrid
#check FixedRank.Radial.Words.sym_tensor_ne_zero
#print axioms FixedRank.Radial.Words.sym_tensor_ne_zero
#check FixedRank.Radial.Words.sym_tensor_weight
#print axioms FixedRank.Radial.Words.sym_tensor_weight
#check FixedRank.Radial.Words.multiplyHigh_injective
#print axioms FixedRank.Radial.Words.multiplyHigh_injective
#check FixedRank.Radial.Words.add_highest
#print axioms FixedRank.Radial.Words.add_highest

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Semigroup).isPrefixOf mod.module then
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
  logInfo m!"Semigroup audit passed for {total} theorem declarations in {count} modules"
