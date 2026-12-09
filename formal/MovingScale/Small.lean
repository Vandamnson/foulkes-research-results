import MovingScale.Count
import MovingScale.Geometric

/-! Uniform control of the product of the count radius and the width.
In particular a large mean transverse exponent forces a small count radius. -/
namespace FixedRank.MovingScale
open Tilt CompactEdge
noncomputable section

theorem budget {B ε : ℝ} (hB : 0 < B) (he : 0 < ε)
    {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1)
    (ht : 0 < t) (ht1 : t ≤ 1) {a : ℕ} (hqa : ε ≤ q^(a+1))
    (hb : tri a (weight z q t) ≤ B*a) :
    z * br t (a+1) ≤ 2*B/ε := by
  have hj := br_nonneg ht (a+1)
  have hw := width_count hz hz1 hq hq1 ht ht1 a
  rw [le_div_iff₀ he]
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < (a:ℝ)+1 by positivity)
  have hh := mul_le_mul_of_nonneg_right hqa (show 0 ≤ z*((a:ℝ)+1)*br t (a+1) by positivity)
  linarith only [hh,hw,hb,hB]

theorem small {B ε δ : ℝ} (hB : 0 < B) (he : 0 < ε) (hd : 0 < δ) :
    ∃ D : ℝ, 0 < D ∧ ∀ (a : ℕ), 0 < a → ∀ z q t : ℝ, 0 < z → z < 1 → 0 < q → q ≤ 1 →
      0 < t → t ≤ 1 → ε ≤ q^(a+1) → tri a (weight z q t) ≤ B*a →
      ∀ s : ℝ, s = tri a (fun i j => (j:ℝ)*weight z q t i j) →
        s ≤ a*tri a (weight z q t) → D*a ≤ s → z ≤ δ := by
  let K := 2*B/ε
  have hk : 0 < K := by unfold K; positivity
  refine ⟨2*B*K/δ,by positivity,?_⟩
  intro a ha z q t hz hz1 hq hq1 ht ht1 hqa hb s hsj hs hD
  have h0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hK : z*br t (a+1) ≤ K := budget hB he hz hz1 hq hq1 ht ht1 hqa hb
  have hm := last_moment hz hz1 hq hq1 ht ht1 a
  rw [← hsj] at hm
  have hn : 0 ≤ tri a (weight z q t) := by
    have hy : 0 ≤ s := (by positivity : 0 ≤ 2*B*K/δ*a).trans hD
    exact nonneg_of_mul_nonneg_right (hy.trans hs) h0
  have hl := width_floor ht ht1 hs hm hn
  rw [div_mul_eq_mul_div,div_le_iff₀ hd] at hD
  apply le_of_mul_le_mul_right _ (show 0 < 2*B*K*a by positivity)
  have hh := mul_le_mul hb hK (mul_nonneg hz.le (br_nonneg ht _)) (by positivity)
  linarith only [mul_le_mul_of_nonneg_left hD hz.le, mul_le_mul_of_nonneg_right hl (mul_pos hz hd).le,
    mul_le_mul_of_nonneg_right hh hd.le]

end
end FixedRank.MovingScale
