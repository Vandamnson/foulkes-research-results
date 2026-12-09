import FixedRank.Expansion
import FixedRank.WideReduction
import Hooks.Finish
import Layers.Schur
import Boundary.Compare
import LargeGap.Coincidence
import LargeGap.Rectangle
import Pieces.Complete
import Capture.Eventual
import BoundedGain.Bulk
import WideRank.RankBand
import CubicTail.CubicBand
import TailScale.TotalCost
import SitePad.Result

/-! Selected results on ordinary Foulkes multiplicities. The conjectural
target is a proposition. The comparison theorems below have restricted
ranges. See the individual statements for their hypotheses. -/

#check FixedRank.FixedRankFoulkes
#check FixedRank.schur_exists
#check FixedRank.schur_extraction
#check FixedRank.schur_third_le_one
#check FixedRank.schur_tail_third
#check FixedRank.Boundary.schur_boundary
#check FixedRank.Universal.same_support
#check FixedRank.Universal.schur_square_last
#check FixedRank.Universal.long_range
#check FixedRank.Pieces.schur_interior_all_ratios
#check FixedRank.BoundedGain.schur_dense
#check FixedRank.WideRank.schur_band
#check FixedRank.CubicTail.schur_band
#check FixedRank.CubicTail.strict
#check FixedRank.TailScale.total_cost
#check FixedRank.SitePad.result
#print axioms FixedRank.Universal.same_support
#print axioms FixedRank.Universal.schur_square_last
#print axioms FixedRank.BoundedGain.schur_dense
#print axioms FixedRank.CubicTail.schur_band
#print axioms FixedRank.CubicTail.strict
