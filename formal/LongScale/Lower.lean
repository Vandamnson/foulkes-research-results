import ScaleWeyl.Ordinary
import EdgeTarget.Threshold

namespace FixedRank.LongScale
open ScaleWeyl
noncomputable section

theorem factors {q t J κ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1)
    (hJ : 0 < J) (hk : 0 < κ) (hsep : κ ≤ (q-t)*J) :
    κ^2 ≤ base q t * J^2 := by
  have hqt := pos_of_mul_pos_left (hk.trans_le hsep) hJ.le
  obtain ⟨h1,h2⟩ := margin hq hq1 (sub_pos.mp hqt).le hJ hsep
  rw [base,sq,sq,mul_mul_mul_comm (1-t) _ J J]
  exact mul_le_mul h1 h2 hk.le (hk.le.trans h1)

theorem loss {B δ κ : ℝ} (hb : 0 < B) (hd : 0 < δ) (hk : 0 < κ) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ r F J : ℝ, δ ≤ r*a → κ^2 ≤ F*J^2 →
      0 < J → J ≤ 2*a →
      Real.exp (-(1:ℝ)*a) * ((a:ℝ)^2*Real.sqrt a*J) ≤ B/2*(r*F) := by
  obtain ⟨N,hN⟩ := EdgeTarget.threshold zero_lt_one (by positivity : 0 < B*δ*κ^2/16) 7
  refine ⟨N+1,?_⟩
  intro a ha r F J hr hf hj hja
  have ha1 : 1 ≤ (a:ℝ) := Nat.one_le_cast.mpr (by omega)
  have ha0 : 0 < (a:ℝ) := zero_lt_one.trans_le ha1
  have hs : Real.sqrt a ≤ (a:ℝ) := Real.sqrt_le_iff.mpr
    ⟨ha0.le,by rw [sq]; exact le_mul_of_one_le_right ha0.le ha1⟩
  have hpos := pos_of_mul_pos_left (hd.trans_le hr) ha0.le
  have h1 := mul_le_mul hr hf (sq_nonneg _) (mul_nonneg hpos.le ha0.le)
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (a:ℝ)*J^2)
  calc
    _ = Real.exp (-(1:ℝ)*a) * ((a:ℝ)^3 * Real.sqrt a * J^3) := by ring
    _ ≤ Real.exp (-(1:ℝ)*a) * ((a:ℝ)^3 * a * (2*a)^3) := by gcongr
    _ ≤ B/2 * (δ*κ^2) := by linarith only [hN a (by omega)]
    _ ≤ _ := (mul_le_mul_of_nonneg_left h1 (by positivity : 0 ≤ B/2)).trans_eq (by ring)

end
end FixedRank.LongScale
