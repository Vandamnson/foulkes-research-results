import LowerCost.Residual
import LowerSeed.AnyRank
import WideRank.RankMargin

/-! Compare the sum of all losses with the new layer, for the
same choice of cubic scale and the same prescribed further rows. -/
namespace FixedRank.WideRank
open Finset LowerCost RankLayer
variable {d : ℕ}

theorem total {n t L : ℕ} {l : Shape (d+2)} (hr : l 1 = n+t)
    (hs : l 2 ≤ 20000*L^3) (hn : n ≤ 3*l 2) (hn' : 0 < n)
    (hL : 10^12 ≤ L) (ht : 10^15*t ≤ l 2)
    (hp : (((n-1:ℕ):ℝ)+mass (extra l))^(mass (extra l)) ≤ Real.exp ((L:ℝ)^2/10)) :
    (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℝ)) < (2:ℝ)^(L^2) := by
  obtain ⟨D,E,hd,he,hm⟩ := margin hL hs (show n-1 ≤ 3*l 2 by omega) ht
  refine lt_of_le_of_lt ?_ hm
  have hc : (Ioc (n-1) (n+t)).card = t+1 := by rw [Nat.card_Ioc]; omega
  have hcr : (t:ℝ)+1 = ((Ioc (n-1) (n+t)).card : ℝ) := by simp [hc]
  rw [mul_assoc ((t:ℝ)+1) _ _,mul_assoc ((t:ℝ)+1) _ _,hcr,← nsmul_eq_mul,← sum_const]
  refine sum_le_sum fun k hk => ?_
  obtain ⟨h₁,h₂⟩ := mem_Ioc.mp hk
  refine (cap (t:=t) (a:=n-1) (k:=k) (l:=l) hd he (by omega) (by omega)).trans ?_
  exact mul_le_mul_of_nonneg_left hp (by positivity)

theorem wins (d : ℕ) :
    ∃ N : ℕ, ∀ n t : ℕ, ∀ l : Shape (d+2), Antitone l → l 1 = n+t →
      N ≤ n → l 2 ≤ n+t → n ≤ 3*l 2 → 3000000000000000*t ≤ n →
      (mass (extra l))^2 < n →
      (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℤ)) <
        (block n (n+t) (tail l) : ℤ) := by
  obtain ⟨P,hP⟩ := extra_power
  obtain ⟨N,hN⟩ := LowerSeed.lower d (10^12+P)
  refine ⟨N+1,?_⟩
  intro n t l hl hr hN' hsn hn ht hw
  obtain ⟨L,hL,hhi,hlo⟩ := hN n t (l 2) (extra l) (extra_anti hl)
    (by omega) hn hsn hw (by omega)
  have hp := hP L (n-1) (mass (extra l)) (by omega) (by omega) (by omega)
  have h₁ := total hr hhi hn (by omega) (by omega) (by omega) hp
  rw [restore,hr]
  have h₂ : (2:ℝ)^(L^2) ≤ block n (n+t) (rows (n+t) (l 2) (extra l)) := by
    exact_mod_cast hlo
  exact_mod_cast h₁.trans_le h₂

end FixedRank.WideRank
