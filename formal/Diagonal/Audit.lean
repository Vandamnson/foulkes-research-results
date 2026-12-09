import Diagonal.Scalar
import Diagonal.Swap
import Diagonal.Squares
import Diagonal.SignedSum
import Diagonal.Tail
import Diagonal.Box
import Diagonal.Formula
import Diagonal.Truncate
import Diagonal.Product
import Diagonal.Project
import Diagonal.Separate
import Diagonal.Frequency
import Diagonal.Signed
import Lean.Util.CollectAxioms
#check FixedRank.Diagonal.atom_integral
#print axioms FixedRank.Diagonal.atom_integral
#check FixedRank.Diagonal.tail_bound
#print axioms FixedRank.Diagonal.tail_bound
#check FixedRank.Diagonal.part_bound
#print axioms FixedRank.Diagonal.part_bound
#check FixedRank.Diagonal.split_atom
#print axioms FixedRank.Diagonal.split_atom
#check FixedRank.Diagonal.box_average
#print axioms FixedRank.Diagonal.box_average
#check FixedRank.Diagonal.separate
#print axioms FixedRank.Diagonal.separate
#check FixedRank.Diagonal.project
#print axioms FixedRank.Diagonal.project
#check FixedRank.Diagonal.projected_frequency
#print axioms FixedRank.Diagonal.projected_frequency
#check FixedRank.Diagonal.alternating_bound
#print axioms FixedRank.Diagonal.alternating_bound
#check FixedRank.Diagonal.signed_integral
#print axioms FixedRank.Diagonal.signed_integral

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Diagonal).isPrefixOf mod.module then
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
  unless count == 13 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Diagonal audit passed for {total} theorem declarations in {count} modules"
