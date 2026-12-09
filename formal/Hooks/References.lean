import Hooks.Trinary
import Hooks.Alternating
import Hooks.MultiPoly
import Hooks.Extrapolate
import Hooks.Rotate
import Hooks.BinaryTail
import Hooks.LabelCard
import Hooks.ChoosePoly
import Hooks.Peel
import Hooks.ColumnRec
import Hooks.Formula
import Hooks.ColumnSum
import Hooks.HookZeros
import Hooks.Palette
import Hooks.Newton
import Hooks.PaletteWeight
import Hooks.Continue
import Hooks.ProfileSign
import Hooks.Profile
import Hooks.Extract
import Hooks.CleanConfig
import Hooks.Match
import Hooks.Finish
import Hooks.Tighten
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
    if (`Hooks).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
