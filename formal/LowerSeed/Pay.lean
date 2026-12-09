import LowerSeed.Reserve
import CubeBand.CubeSeed

/-! Lift the exponential three-row family to an arbitrary fixed rank.
The scale is selected after reserving an equal number of slots and
units of both leading tail rows. -/
namespace FixedRank.LowerSeed
open RankLayer
variable {d : ℕ}

theorem pay {n t s L h : ℕ} {v : Fin d → ℕ}
    (hres : 0 < block h (n+t) (rows h h v))
    (hn : h+4 ≤ n) (hs : h ≤ s) (hsn : s ≤ n+t)
    (hgain : 2^(L^2) ≤ FreeLayer.block (n-h) (n-h+t) (n-h+t) (s-h)) :
    2^(L^2) ≤ block n (n+t) (rows (n+t) s v) := by
  have hraise := hgain.trans (FreeLayer.block_raise _ _ _ (show n-h+t ≤ n+t by omega))
  obtain ⟨m,hm⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : n-h ≠ 0)
  rw [hm] at hraise
  have ht : m+1+t+(s-h)+(m+1+t) ≤ m*(n+t) := by
    have := Nat.mul_le_mul_right (n+t) (show 3 ≤ m by omega)
    omega
  rw [← pad_block d (show s-h ≤ m+1+t by omega) ht] at hraise
  have hp := hraise.trans (block_add hres)
  rw [rows_add,zero_add,show m+1+h=n by omega,show m+1+t+h=n+t by omega,
    Nat.sub_add_cancel hs] at hp
  exact hp

end FixedRank.LowerSeed
