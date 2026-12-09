import ScaleBox.Gap
import LargeGap.Rectangle

namespace FixedRank.ScaleWeyl
open EdgeWall

theorem gap_scale {a L q K T : ℝ} (ha : 1 ≤ a) (hk : 0 < K)
    (hgap : L-1 ≤ 8*a^3*(1-q)*K)
    (hwide : (1+8*T*K)*(a*Real.sqrt a) ≤ L) :
    T ≤ a*Real.sqrt a*(1-q) := by
  have h0 := zero_lt_one.trans_le ha
  have h1 : 1 ≤ a*Real.sqrt a := one_le_mul_of_one_le_of_one_le ha
    (by simpa using Real.sqrt_le_sqrt ha)
  apply le_of_mul_le_mul_left _ (by positivity : 0 < 8*K*(a*Real.sqrt a))
  calc
    _ ≤ 8*a^3*(1-q)*K := by linarith only [hwide,hgap,h1]
    _ = _ := by ring_nf; rw [Real.sq_sqrt h0.le]; ring

theorem square {u : ℝ} (hu : 0 < u) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape 2, IsShape a b l →
      u*(a:ℝ)^2 ≤ l 2 → Compare a b l := by
  obtain ⟨K,hK⟩ := exists_nat_gt (1/u)
  have hk : 0 < K := Nat.cast_pos.mp ((by positivity : 0 < 1/u).trans hK)
  obtain ⟨N,hN⟩ := Universal.square_last 0 K hk
  refine ⟨N,?_⟩
  intro a b ha hab l hl hu'
  apply hN a b ha hab l hl
  change a^2 ≤ K*l 2
  have h : (a:ℝ)^2 ≤ (K:ℝ)*l 2 := by
    have h1 := (div_lt_iff₀ hu).mp hK
    linarith only [mul_le_mul_of_nonneg_right h1.le (sq_nonneg (a:ℝ)),
      mul_le_mul_of_nonneg_left hu' (Nat.cast_nonneg (α:=ℝ) K)]
  exact_mod_cast h

end FixedRank.ScaleWeyl
