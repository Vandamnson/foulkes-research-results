import Mathlib.Combinatorics.Enumerative.Partition.Glaisher
import FixedRank.Marked

/-! Identify the scalar series in the short-row expansion directly
with the counts used in the growth estimates. -/
namespace FixedRank
open PowerSeries PowerSeries.WithPiTopology

theorem noOnes_product (R : Type*) [CommSemiring R] [TopologicalSpace R]
    [T2Space R] [IsTopologicalSemiring R] :
    HasProd (fun i : ℕ => if 2 ≤ i+1 then ∑' j : ℕ, (X : PowerSeries R) ^ ((i+1)*j) else 1)
      (PowerSeries.mk fun n => (noOnesCount n : R)) :=
  Nat.Partition.hasProd_powerSeriesMk_card_restricted R (fun i => 2 ≤ i)

end FixedRank
