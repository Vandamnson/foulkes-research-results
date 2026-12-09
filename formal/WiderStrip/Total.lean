import WiderStrip.Power
import WiderStrip.WideCost
import WiderStrip.WideSeed

namespace FixedRank.WiderStrip
open FreeLayer Finset

theorem total {n D t : ℕ} {l : Shape 2} (hr : l 1 = n+t)
    (hs : l 2 ≤ 100*D^2) (hn : n ≤ 3*l 2)
    (hD : 302 ≤ D) (hDn : D ≤ n) (ht : 16*t ≤ D) (hR : (Real.exp 104)^2 ≤ D) :
    (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℝ)) ≤ (D:ℝ)^D := by
  have hh : n ≤ 300*D^2 := by omega
  refine le_trans ?_ (margin hD hR hh ht)
  have hc : (Ioc (n-1) (n+t)).card = t+1 := by rw [Nat.card_Ioc]; omega
  rw [← Nat.cast_one (R:=ℝ),← Nat.cast_add,← hc,← nsmul_eq_mul,← sum_const]
  refine sum_le_sum fun k hk => ?_
  obtain ⟨h₁,h₂⟩ := mem_Ioc.mp hk
  have h := cost_le (a:=n-1) (k:=k) (t:=t) (l:=l) (by omega) (by omega) (by omega)
  refine (Nat.cast_le.mpr h).trans ?_
  rw [Nat.cast_mul,Nat.cast_pow]
  exact mul_le_mul (partition_exp (by omega : 0 < D) (by omega) hs)
    (pow_le_pow_left₀ (by positivity) (by exact_mod_cast
      (show n-1+t ≤ n+t by omega)) _) (by positivity) (by positivity)

theorem wins :
    ∃ S : ℕ, ∀ n t : ℕ, ∀ l : Shape 2, l 1 = n+t → S ≤ l 2 → l 2 ≤ n+t →
      n ≤ 3*l 2 → 1000000*t^2 ≤ n →
      (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℤ)) <
        (block n (n+t) (n+t) (l 2) : ℤ) := by
  obtain ⟨S,hS⟩ := large
  refine ⟨S,?_⟩
  intro n t l hr hs hsn hns ht
  obtain ⟨D,hD,hDn,hsize,htD,hR,h⟩ := hS n (l 2) t hs hsn hns ht
  exact_mod_cast (total hr hsize hns hD hDn htD hR).trans_lt h

end FixedRank.WiderStrip
