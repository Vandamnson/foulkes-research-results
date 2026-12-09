import Series.Threshold
import Series.Expansion
import Series.Reciprocal
import Series.Fibers
import Series.PieriRule
import Series.RelabelPair
import Layers.Core
import Series.TailKernel
import Series.Convolution
import Series.Select
import Series.Slice
import Series.Inverse
import Series.Products
import Series.Refine
import Series.PairWeight
import Series.Branch
import Layers.Uncharge
import Layers.Gate
import Series.ProdChar
import Layers.Tagged
import Series.Adjoin
import Series.SplitBlock
import Series.PairMap
import Series.Weight
import Series.Stable
import Layers.Formula
import Series.LinearSlots
import Layers.PairTags
import Layers.Clipped
import Layers.OversizeSplit
import Series.PairCoefficient
import Layers.Interior
import Layers.Oversize
import Layers.Exceptional
import Layers.TwoTerms
import Layers.PairGate
import Layers.ChargeSum
import Layers.Gap
import Layers.Positive
import Layers.Restriction
import Layers.Schur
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
    if (`Layers).isPrefixOf mod.module || (`Series).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
