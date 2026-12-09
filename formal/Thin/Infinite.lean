import Thin.Continuity
import Thin.Limit

/-! The double-strip cancellation is exact over integer formal power
series. At coefficient r it suffices to use r+3 letters before removal. -/
namespace FixedRank.Thin
open PowerSeries Finset
noncomputable section
variable {d : ℕ}

theorem infinite_remove_two {S : Finset (Shape d)} (hS : Downward S)
    (l : Shape d) (hl : l ∈ S) :
    removeLetter S X (removeLetter S 1 (infinitePrincipal S)) l =
      X^(2*mass l) * infinitePrincipal S l := by
  ext r
  have hc (i : ℕ) (hi : i ≤ r) (m : Shape d) :
      PowerSeries.coeff i (removeLetter S 1 (infinitePrincipal S) m) =
      PowerSeries.coeff i (removeLetter S 1 (geometric S (r+1+2)) m) :=
    remove_congr 1 _ _ (fun _ ht j hj => infinite_coeff (by omega) ht) m
  have h := principal_remove_two hS (X : PowerSeries ℤ) (r+1) l hl
  change removeLetter S X (removeLetter S 1 (geometric S (r+1+2))) l =
    X^(2*mass l) * geometric S (r+1) l at h
  rw [remove_congr X _ (removeLetter S 1 (geometric S (r+1+2)))
    (fun m _ i hi => hc i hi m) l,h]
  exact coeff_left_mul_congr _ _ _ fun i hi => (infinite_coeff (by omega) hl).symm

theorem signed_strips (l : Shape d) (hl : Antitone l) :
    (∑ t ∈ below l, if Vertical l t then
      (-X : PowerSeries ℤ)^(mass l - mass t) * ∑ m ∈ below l,
        if Vertical t m then (-1 : PowerSeries ℤ)^(mass t - mass m) *
          infinitePrincipal (below l) m else 0
      else 0) = X^(2*mass l) * infinitePrincipal (below l) l :=
  infinite_remove_two (below_down l) l ((mem_below l l).mpr ⟨hl,fun _ => le_rfl⟩)

end
end FixedRank.Thin
