import Extraction.Full
import Extraction.Torus
import Extraction.Denominator
import Extraction.Upper
import Extraction.Falling
import Extraction.GaussianBounds
import Extraction.Rare
import Extraction.Weights
import Extraction.AverageBounds
import Extraction.RealDenom
import Extraction.Poisson
import Extraction.GeometricLaw
import Extraction.Perturb
import Extraction.RareBlock
import Extraction.Alternating
import Extraction.Gaussian
import Extraction.PoissonMass
import Extraction.ApproxBlock
import Extraction.Density
import Extraction.Integral
import Extraction.GaussianModel
import Extraction.PoissonFourier
import Extraction.Comparison
import Extraction.Anchor
import Extraction.Factor
import Extraction.RareSign
import Extraction.Threshold
import Extraction.Signed
import Extraction.Sparse
import Extraction.MixedSign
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
    if (`Extraction).isPrefixOf mod.module then
      for c in data.constants do
        let kind := if c.isTheorem then "theorem" else "declaration"
        rows := rows.push s!"D\t{mod.module}\t{kind}\t{c.name}"
        for ref in c.getUsedConstantsAsSet do
          if let some idx := env.getModuleIdxFor? ref then
            let src := modNames[idx.toNat]!
            if (`Extraction).isPrefixOf src || (`Concentration).isPrefixOf src || (`SourceMode).isPrefixOf src || (`Tilt).isPrefixOf src || (`ProfileGain).isPrefixOf src || (`Matched).isPrefixOf src || (`Cross).isPrefixOf src || (`Arc).isPrefixOf src || (`Bulk).isPrefixOf src || (`Transition).isPrefixOf src || (`Capture).isPrefixOf src || (`Allocation).isPrefixOf src || (`Thin).isPrefixOf src || (`Reduction).isPrefixOf src || (`Library).isPrefixOf src || (`Placement).isPrefixOf src || (`Errors).isPrefixOf src || (`Boundary).isPrefixOf src || (`Square).isPrefixOf src || (`Hooks).isPrefixOf src || (`Series).isPrefixOf src || (`Layers).isPrefixOf src ||
                (`Quadratic).isPrefixOf src || (`FixedRank).isPrefixOf src || (`Mathlib).isPrefixOf src then
              let refKind := if (env.find? ref).any (·.isTheorem) then "theorem" else "declaration"
              rows := rows.push s!"R\t{mod.module}\t{c.name}\t{src}\t{refKind}\t{ref}"
  unless rows.size > 0 do throwError "No project declarations found"
  IO.println (String.intercalate "\n" rows.toList)
