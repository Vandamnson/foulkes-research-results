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
import Lean.Util.FoldConsts

/-! Direct references from the stored declarations. Include generated
and private declarations, so their library dependencies are visible.
This report is separate from the proof-dependency safety check. -/
set_option maxHeartbeats 4000000 in
open Lean in
run_cmd do
  let env ← getEnv
  let modNames := env.header.moduleNames
  let mut rows : Array String := #[]
  for mod in env.header.modules, data in env.header.moduleData do
    if (`Boundary).isPrefixOf mod.module || (`Square).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Square).isPrefixOf src || (`Boundary).isPrefixOf src || (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
