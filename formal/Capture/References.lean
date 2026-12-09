import Allocation.Blocks
import Allocation.Positive
import Capture.Payment
import Capture.SmallCode
import Capture.Cutoff
import Capture.LogBound
import Capture.Variance
import Allocation.ProdBlock
import Allocation.Trivial
import Allocation.Evaluate
import Capture.VarianceFailure
import Allocation.Character
import Allocation.Peak
import Allocation.Degree
import Allocation.Extras
import Allocation.Refinement
import Allocation.Detach
import Allocation.LinearPair
import Allocation.SplitLinear
import Capture.Pairs
import Allocation.LowTags
import Allocation.Relabel
import Allocation.Reserve
import Capture.Gain
import Allocation.Move
import Capture.Profile
import Allocation.Cost
import Allocation.Recover
import Allocation.Size
import Capture.Realize
import Allocation.Assignment
import Capture.Targets
import Capture.Count
import Capture.Polynomial
import Capture.Separation
import Capture.Inject
import Capture.Bound
import Capture.Short
import Capture.Eventual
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
    if (`Allocation).isPrefixOf mod.module || (`Capture).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Allocation).isPrefixOf src || (`Capture).isPrefixOf src || (`Placement).isPrefixOf src || (`Errors).isPrefixOf src || (`Boundary).isPrefixOf src || (`Square).isPrefixOf src || (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
