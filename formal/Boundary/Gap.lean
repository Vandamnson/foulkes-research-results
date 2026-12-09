import Boundary.Term
import Layers.Gap

/-! At the boundary the active profiles still occur, with the single
correction computed by the quadratic character. -/
namespace FixedRank.Boundary
open Finset Layers
variable {d a b : ℕ} {l : Shape (d+2)}

theorem corrected_gap (ha : 1 ≤ a) (hab : a < b) (hl : Antitone l)
    (ht : mass (tail l) + l 2 = 2*a+3) (hu : 2 ≤ l 2) :
    coeff b a l - coeff a b l =
      (∑ p : CorePair (mass (tail l)) d,
        if active a b (l 1) (p.1.val.sum 0) p.2.val.card then
          weightTerm (tail (tail l)) (pairWeight p) else 0) -
      coeff (edgeDegree a l) 2 (edgeShape l) := by
  have hl' : Antitone (tail l) := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
  have hT : mass (tail l) ≤ 2*a+1 := by omega
  have h2 : tail (tail l) 0 ≤ a+1 := by
    have hh : tail (tail l) 0 = l 2 := rfl
    have he := slot_le_mass (tail l) (1 : Fin (d+2))
    change l 2 ≤ mass (tail l) at he
    omega
  rw [coeff_pair ha hl (by omega) (by omega) (by omega),
    coeff_corrected (show 1 ≤ b by omega) hl hT ht, charge_pair_sum l hT (by omega),
    edge_total (show 2 ≤ b by omega) hl ht hu, ← sub_sub]
  apply congrArg (fun z => z - coeff (edgeDegree a l) 2 (edgeShape l))
  have hf := fullSum_sub ha hab.le (tail l) hl' hT h2
  rw [← empty_window] at hf
  have ar (x y u v z : ℤ) (h : y - x = z) :
      (x - v) - (y - u) = (u-v)-z := by omega
  rw [ar _ _ _ _ _ hf,← sum_sub_distrib,← sum_sub_distrib]
  refine sum_congr rfl fun p _ => ?_
  rw [pair_diff hab.le]
  by_cases hz : p.2.val.card = 0 <;> simp [hz,active,window]

end FixedRank.Boundary
