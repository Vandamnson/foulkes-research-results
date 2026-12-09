import Square.Base
import Square.BranchUnique
import Square.SliceBranch
import Square.Pieri
import Square.Fibers
import Square.Reflect
import Square.Split
import Square.Rows
import Square.Triangle
import Boundary.Parameters
import Boundary.Perm
import Boundary.Support
import Boundary.Erase
import Boundary.Profile
import Square.Restrict
import Square.Slack
import Boundary.Correction
import Boundary.Equations
import Boundary.Family
import Square.Decomposition
import Boundary.Term
import Boundary.Pay
import Boundary.Gap
import Boundary.Compare
import Boundary.Exclusion
import Lean.Util.CollectAxioms
#check FixedRank.Square.square_coeff
#print axioms FixedRank.Square.square_coeff
#check FixedRank.Boundary.edge_total
#print axioms FixedRank.Boundary.edge_total
#check FixedRank.Boundary.corrected_gap
#print axioms FixedRank.Boundary.corrected_gap
#check FixedRank.Boundary.gain_one
#print axioms FixedRank.Boundary.gain_one
#check FixedRank.Boundary.boundary_compare
#print axioms FixedRank.Boundary.boundary_compare
#check FixedRank.Boundary.schur_boundary
#print axioms FixedRank.Boundary.schur_boundary
#check FixedRank.failing_beyond
#print axioms FixedRank.failing_beyond

open Lean in
run_cmd do
  let env ← getEnv
  let mut count : Nat := 0
  let mut total : Nat := 0
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Square).isPrefixOf mod.module || (`Boundary).isPrefixOf mod.module then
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
  unless count == 25 && total > 0 do throwError "Incomplete audit, {count} modules"
  logInfo m!"Boundary audit passed for {total} theorem declarations in {count} modules"
