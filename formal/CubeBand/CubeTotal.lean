import DoubleEuler.Cap
import CubeBand.CubeMargin
import CubeBand.CubeSeed
import CubeBand.CubeScale

/-! Compare the total cap loss with the surviving dimension at
the same cubic scale. -/
namespace FixedRank.CubeBand
open FreeLayer Finset

theorem total {n t L : ℕ} {l : Shape 2} (hr : l 1 = n+t)
    (hs : l 2 ≤ 10000*L^3) (hn : n ≤ 3*l 2) (hn' : 0 < n)
    (hL : 10^12 ≤ L) (ht : 10^15*t ≤ l 2) :
    (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℝ)) < (2:ℝ)^(L^2) := by
  obtain ⟨D,E,hd,he,hm⟩ := margin hL hs (show n-1 ≤ 3*l 2 by omega) ht
  refine lt_of_le_of_lt ?_ hm
  have hc : (Ioc (n-1) (n+t)).card = t+1 := by rw [Nat.card_Ioc]; omega
  have hcr : (t:ℝ)+1 = ((Ioc (n-1) (n+t)).card : ℝ) := by simp [hc]
  rw [mul_assoc,hcr,← nsmul_eq_mul,← sum_const]
  refine sum_le_sum fun k hk => ?_
  obtain ⟨h₁,h₂⟩ := mem_Ioc.mp hk
  exact DoubleEuler.cap (t:=t) (a:=n-1) (k:=k) (l:=l) hd he (by omega) (by omega)

theorem wins :
    ∃ S : ℕ, ∀ n t : ℕ, ∀ l : Shape 2, l 1 = n+t → S ≤ l 2 → l 2 ≤ n+t →
      n ≤ 3*l 2 → 3000000000000000*t ≤ n →
      (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℤ)) <
        (block n (n+t) (n+t) (l 2) : ℤ) := by
  obtain ⟨N,hN⟩ := lower
  obtain ⟨S,hS⟩ := scale (N+10^12)
  refine ⟨S+1,?_⟩
  intro n t l hr hs hsn hn ht
  obtain ⟨L,hL,hlo,hhi⟩ := hS (l 2) (by omega)
  have h₁ := total hr hhi hn (by omega) (by omega) (by omega)
  have h₂ := hN L n t (l 2) (by omega) hlo hsn (by omega)
  have h₃ : (2:ℝ)^(L^2) ≤ block n (n+t) (n+t) (l 2) := by exact_mod_cast h₂
  exact_mod_cast h₁.trans_le h₃

end FixedRank.CubeBand
