import CubicTail.CubicSeed
import CubicTail.CubicSize
import TailScale.TotalCost

/-! Compare a three-coordinate construction with the full
multidimensional upper bound when the further mass is O(n^(2/3)). -/
namespace FixedRank.CubicTail
open RankLayer LowerCost Finset

theorem wins (d K : ℕ) :
    ∃ A N : ℕ, 600 ≤ A ∧ ∀ n t : ℕ, ∀ l : Shape (d+2), Antitone l → l 1 = n+t →
      N ≤ n → l 2 ≤ n+t → n ≤ 3*l 2 → A*t ≤ n →
      (mass (extra l))^3 ≤ K*n^2 →
      (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℤ)) <
        (block n (n+t) (tail l) : ℤ) := by
  obtain ⟨C,hc,hC⟩ := control d K
  obtain ⟨A,N,ha,hN⟩ := TailScale.total_cost (d+1) 3 C hc
  obtain ⟨M,hM⟩ := lower d K 1
  refine ⟨A+600,N+M,by omega,?_⟩
  intro n t l hl hr hn hsn hns ht hw
  rw [Nat.add_mul] at ht
  obtain ⟨L,hL,hhi,hlo⟩ := hM n t (l 2) (extra l) (extra_anti hl)
    (by omega) hns hsn hw (by omega)
  obtain ⟨H,hh,hmin,hmax,_⟩ := TailScale.balance (tail l)
  have h₁ : tail l 0 = n+t := (congrArg l (one_index d)).trans hr
  have h₂ : tail l (0 : Fin (d+1)).succ = l 2 := congrArg l (two_index d)
  have hu (i : Fin (d+2)) : tail l i ≤ 2*n := by
    have h : tail l i ≤ tail l 0 := hl (Fin.succ_le_succ_iff.mpr (Fin.zero_le i))
    omega
  have hcost := hN n t H l (0 : Fin (d+1)).succ (by omega) (by omega) h₁ hu
    (Fin.succ_ne_zero _).symm (by rw [h₂]; exact hns) hh hmin hmax
  have hctrl := hC n L H l hL (by omega) (by omega) (by omega) hw hmin
  rw [restore,hr]
  refine hcost.trans_le ?_
  exact_mod_cast (Nat.pow_le_pow_right (by decide : 0 < 2) hctrl).trans hlo

end FixedRank.CubicTail
