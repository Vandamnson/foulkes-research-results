import TripleCode.Labels
import TripleCode.Odd
import TripleCode.Extract
import TripleCode.Detector
import Lean.Util.CollectAxioms
#check FixedRank.TripleCode.key_eval
#print axioms FixedRank.TripleCode.key_eval
#check FixedRank.TripleCode.Matches.even_pos
#print axioms FixedRank.TripleCode.Matches.even_pos
#check FixedRank.TripleCode.recover
#print axioms FixedRank.TripleCode.recover
#check FixedRank.TripleCode.separate
#print axioms FixedRank.TripleCode.separate
#check FixedRank.TripleCode.Detects.unique
#print axioms FixedRank.TripleCode.Detects.unique
#check FixedRank.TripleCode.Detects.mul_left
#print axioms FixedRank.TripleCode.Detects.mul_left
#check FixedRank.TripleCode.detects_sum
#print axioms FixedRank.TripleCode.detects_sum
#check FixedRank.TripleCode.detects_const
#print axioms FixedRank.TripleCode.detects_const
#check FixedRank.TripleCode.detects_signature
#print axioms FixedRank.TripleCode.detects_signature
#check FixedRank.TripleCode.cells_card
#print axioms FixedRank.TripleCode.cells_card
#check FixedRank.TripleCode.code_card
#print axioms FixedRank.TripleCode.code_card
#check FixedRank.TripleCode.left_even
#print axioms FixedRank.TripleCode.left_even
#check FixedRank.TripleCode.right_even
#print axioms FixedRank.TripleCode.right_even
#check FixedRank.TripleCode.left_pos
#print axioms FixedRank.TripleCode.left_pos
#check FixedRank.TripleCode.right_pos
#print axioms FixedRank.TripleCode.right_pos
#check FixedRank.TripleCode.left_le
#print axioms FixedRank.TripleCode.left_le
#check FixedRank.TripleCode.right_le
#print axioms FixedRank.TripleCode.right_le
#check FixedRank.TripleCode.left_ne_right
#print axioms FixedRank.TripleCode.left_ne_right
#check FixedRank.TripleCode.sum_left
#print axioms FixedRank.TripleCode.sum_left
#check FixedRank.TripleCode.sum_right
#print axioms FixedRank.TripleCode.sum_right
#check FixedRank.TripleCode.decode
#print axioms FixedRank.TripleCode.decode
#check FixedRank.TripleCode.odd_eval
#print axioms FixedRank.TripleCode.odd_eval
#check FixedRank.TripleCode.odd_linear
#print axioms FixedRank.TripleCode.odd_linear
#check FixedRank.TripleCode.odd_product
#print axioms FixedRank.TripleCode.odd_product

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`TripleCode).isPrefixOf mod.module then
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
  unless count == 4 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"TripleCode audit passed for {total} theorem declarations in {count} modules"
