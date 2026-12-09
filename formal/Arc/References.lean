import Cross.First
import Cross.Strips
import Cross.Vertical
import Cross.Monomial
import Cross.Slice
import Cross.Vander
import Arc.Bernoulli
import Arc.Fourier
import Bulk.Box
import Bulk.Off
import Cross.Weak
import Cross.Subsets
import Cross.Profile
import Cross.Rect
import Cross.Raw
import Arc.Sup
import Arc.Truncate
import Bulk.Line
import Cross.Commute
import Cross.Unsigned
import Cross.Peel
import Arc.Center
import Bulk.Rates
import Cross.Nonnegative
import Cross.Head
import Bulk.Family
import Bulk.Harmonic
import Bulk.Third
import Bulk.Upper
import Cross.Double
import Bulk.Count
import Bulk.Normalized
import Cross.Extract
import Cross.Formula
import Cross.Reciprocal
import Cross.Equal
import Cross.Signed
import Cross.Reflection
import Arc.Bridge
import Arc.Phase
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
    if (`Cross).isPrefixOf mod.module || (`Arc).isPrefixOf mod.module || (`Bulk).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Cross).isPrefixOf src || (`Arc).isPrefixOf src || (`Bulk).isPrefixOf src || (`Transition).isPrefixOf src || (`Capture).isPrefixOf src || (`Allocation).isPrefixOf src || (`Thin).isPrefixOf src || (`Reduction).isPrefixOf src || (`Library).isPrefixOf src || (`Placement).isPrefixOf src || (`Errors).isPrefixOf src || (`Boundary).isPrefixOf src || (`Square).isPrefixOf src || (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
