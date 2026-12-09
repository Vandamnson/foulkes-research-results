import TripleChart.Flip
import TripleChart.Realize
import TripleChart.Signed
import TripleChart.Frame
import TripleChart.Anchors
import TripleChart.OrbitEval
import TripleChart.Stable
import TripleChart.UniformForm
import TripleChart.Coordinates
import TripleChart.PureTerm
import TripleChart.Motion
import TripleChart.Survivors
import TripleChart.Invisible
import TripleChart.OrbitTest
import TripleChart.Exponential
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
    if (`TripleChart).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`TripleChart).isPrefixOf src || (`TripleCode).isPrefixOf src || (`WiderStrip).isPrefixOf src || (`FirstStrip).isPrefixOf src || (`FreeLayer).isPrefixOf src || (`CapSlice).isPrefixOf src || (`BoundedGain).isPrefixOf src || (`BinaryGain).isPrefixOf src || (`BinarySource).isPrefixOf src || (`TagProduct).isPrefixOf src || (`BinaryLoss).isPrefixOf src || (`OrderedCount).isPrefixOf src || (`BinaryLift).isPrefixOf src || (`DegreePad).isPrefixOf src || (`AnchorClasses).isPrefixOf src || (`BinaryBridge).isPrefixOf src || (`PowerEdge).isPrefixOf src || (`LongScale).isPrefixOf src || (`LongEdge).isPrefixOf src || (`ScaleWeyl).isPrefixOf src || (`ScaleBox).isPrefixOf src || (`MovingScale).isPrefixOf src || (`WideEdge).isPrefixOf src || (`EdgeTarget).isPrefixOf src || (`TiltBridge).isPrefixOf src || (`BinaryTilt).isPrefixOf src || (`EdgeOrdinary).isPrefixOf src || (`RealBox).isPrefixOf src || (`EdgeError).isPrefixOf src || (`EdgeTransfer).isPrefixOf src || (`EdgeProfile).isPrefixOf src || (`EdgeWall).isPrefixOf src || (`EdgeNormal).isPrefixOf src || (`EdgeEnergy).isPrefixOf src || (`Variation).isPrefixOf src || (`CompactEdge).isPrefixOf src || (`Shells).isPrefixOf src || (`Margin).isPrefixOf src || (`LargeGap).isPrefixOf src || (`Separator).isPrefixOf src || (`Support).isPrefixOf src || (`Packets).isPrefixOf src || (`Pieces).isPrefixOf src || (`Abundance).isPrefixOf src || (`Semigroup).isPrefixOf src || (`Grouping).isPrefixOf src || (`Cluster).isPrefixOf src || (`Blocks).isPrefixOf src || (`Contrast).isPrefixOf src || (`BoxFlux).isPrefixOf src || (`Separated).isPrefixOf src || (`TiltIntegral).isPrefixOf src || (`TiltGaussian).isPrefixOf src || (`TiltMean).isPrefixOf src || (`WeightedCycles).isPrefixOf src || (`TiltGain).isPrefixOf src || (`Window).isPrefixOf src || (`Growth).isPrefixOf src || (`Diagonal).isPrefixOf src || (`Central).isPrefixOf src || (`Moments).isPrefixOf src || (`Weighted).isPrefixOf src || (`Decay).isPrefixOf src || (`Cycles).isPrefixOf src || (`Proxy).isPrefixOf src || (`Walls).isPrefixOf src || (`Conditioned).isPrefixOf src || (`Saddle).isPrefixOf src || (`RareCells).isPrefixOf src || (`Coupling).isPrefixOf src || (`Extraction).isPrefixOf src || (`Concentration).isPrefixOf src || (`SourceMode).isPrefixOf src || (`Tilt).isPrefixOf src || (`ProfileGain).isPrefixOf src || (`Matched).isPrefixOf src || (`Cross).isPrefixOf src || (`Arc).isPrefixOf src || (`Bulk).isPrefixOf src || (`Transition).isPrefixOf src || (`Capture).isPrefixOf src || (`Allocation).isPrefixOf src || (`Thin).isPrefixOf src || (`Reduction).isPrefixOf src || (`Library).isPrefixOf src || (`Placement).isPrefixOf src || (`Errors).isPrefixOf src || (`Boundary).isPrefixOf src || (`Square).isPrefixOf src || (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
