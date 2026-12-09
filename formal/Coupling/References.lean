import Coupling.External
import Coupling.Transverse
import Coupling.Reality
import Coupling.Converge
import Coupling.Nested
import Coupling.WeylIntegral
import Coupling.Central
import Coupling.TargetLimit
import Coupling.ComplexError
import Coupling.AdjacentMarginal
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
    if (`Coupling).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Coupling).isPrefixOf src || (`RareCells).isPrefixOf src || (`Coupling).isPrefixOf src || (`Extraction).isPrefixOf src || (`Concentration).isPrefixOf src || (`SourceMode).isPrefixOf src || (`Tilt).isPrefixOf src || (`ProfileGain).isPrefixOf src || (`Matched).isPrefixOf src || (`Cross).isPrefixOf src || (`Arc).isPrefixOf src || (`Bulk).isPrefixOf src || (`Transition).isPrefixOf src || (`Capture).isPrefixOf src || (`Allocation).isPrefixOf src || (`Thin).isPrefixOf src || (`Reduction).isPrefixOf src || (`Library).isPrefixOf src || (`Placement).isPrefixOf src || (`Errors).isPrefixOf src || (`Boundary).isPrefixOf src || (`Square).isPrefixOf src || (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
