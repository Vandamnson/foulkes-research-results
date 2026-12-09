import Margin.Uniform
import Mathlib.Analysis.SpecificLimits.Normed

/-! Each added diagonal of the ternary alphabet has a uniformly
positive log margin at the target radii, on the compact weighted
range. The horizon is the inner degree plus one. -/
namespace FixedRank.Margin
open Finset
noncomputable section

private theorem missing {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ L : ℝ, 0 ≤ L ∧ ∀ (A b : ℕ) (z t : ℝ), 0 < z → z ≤ ρ → 0 ≤ t → t ≤ ρ →
      (∑ j ∈ range (b+1), ((A-(A-j) : ℕ) : ℝ) * occ (z*t^j)) ≤ L := by
  let f (j : ℕ) := (j:ℝ)*ρ^j
  have hs : Summable f := by
    have h : ‖ρ‖ < 1 := by rwa [Real.norm_eq_abs,abs_of_nonneg hr]
    simpa only [pow_one,f] using summable_pow_mul_geometric_of_norm_lt_one (r:=ρ) 1 h
  have hf (j) : 0 ≤ f j := mul_nonneg (Nat.cast_nonneg _) (pow_nonneg hr _)
  refine ⟨(∑' j, f j)/(1-ρ),div_nonneg (tsum_nonneg hf) (sub_nonneg.mpr hr1.le),?_⟩
  intro A b z t hz hzρ ht htρ
  refine le_trans ?_ (div_le_div_of_nonneg_right
    (hs.sum_le_tsum (range (b+1)) (fun j _ => hf j)) (sub_nonneg.mpr hr1.le))
  rw [div_eq_mul_inv, sum_mul]
  apply sum_le_sum
  intro j _
  have hu : z*t^j ≤ ρ := (mul_le_of_le_one_right hz.le
    (pow_le_one₀ ht (htρ.trans hr1.le))).trans hzρ
  have hρ : z*t^j ≤ ρ^j := (mul_le_of_le_one_left (pow_nonneg ht _)
    (hzρ.trans hr1.le)).trans (pow_le_pow_left₀ ht htρ j)
  rw [← div_eq_mul_inv,occ,← mul_div_assoc]
  exact div_le_div₀ (hf j) (mul_le_mul (Nat.cast_le.mpr (show A-(A-j) ≤ j by omega)) hρ
    (mul_nonneg hz.le (pow_nonneg ht _)) (Nat.cast_nonneg _))
    (sub_pos.mpr hr1) (sub_le_sub_left hu _)

theorem ternary {c ρ : ℝ} (hc : 0 < c) (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ A b : ℕ, N ≤ A → A ≤ b →
    ∀ z q t : ℝ, 0 < z → z ≤ ρ → 0 < q → q ≤ 1 → 0 ≤ t → t ≤ ρ →
      c ≤ q^A → c ≤ z*t →
      (∑ j ∈ range (b+1), total q (z*t^j) (A-j)) = (b:ℝ) →
      (b:ℝ) ≤ (1+κ)*A → ∀ r : ℕ, A ≤ r → r ≤ b →
        Real.log z + κ ≤ ∑ j ∈ range (r+1), Real.log (1 - q^(r-j) * (z*t^j)) := by
  obtain ⟨L,hL,hm⟩ := missing hr hr1
  obtain ⟨κ,hκ,N,hN⟩ := uniform c L hc hL
  refine ⟨κ,hκ,N+1,?_⟩
  intro A b ha hb z q t hz hzr hq hq1 ht htr hqA hzt hn hcnt r har hrb
  have hu (j : ℕ) (_ : j ∈ range (b+1)) : 0 ≤ z*t^j ∧ z*t^j < 1 := by
    exact ⟨mul_nonneg hz.le (pow_nonneg ht _),
      (mul_le_of_le_one_right hz.le (pow_le_one₀ ht (htr.trans hr1.le))).trans_lt
        (hzr.trans_lt hr1)⟩
  have h1 : 1 ∈ (range (b+1)).erase 0 := by simp; omega
  have h := hN A (by omega) q hq hq1 hqA ℕ (range (b+1)) 0 1 (by simp) h1
    (fun j => z*t^j) (fun j => A-j) hu (by simpa using hz) (by simp)
    (by simpa using hzt) (hn.le.trans hcnt) (hm A b z t hz hzr ht htr)
    (range (r+1)) (range_mono (by omega)) (fun j => r-j) (fun _ _ => Nat.sub_le_sub_right har _)
  simpa only [pow_zero,mul_one] using h

end
end FixedRank.Margin
