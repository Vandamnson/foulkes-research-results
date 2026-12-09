import ScaleBox.Coercive
import ScaleBox.Upper
import EdgeProfile.Uniform

/-! The signed Gaussian estimate remains uniform as the transverse
radius tends to one and the count radius tends to zero. -/
namespace FixedRank.ScaleBox
open Finset Tilt EdgeNormal EdgeProfile
noncomputable section

theorem width_upper {a : ℕ} (ha : 1 ≤ a) {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1) :
    br t (a+1) ≤ 2*(a:ℝ) := by
  have ha1 : 1 ≤ (a:ℝ) := by exact_mod_cast ha
  calc
    _ ≤ ∑ _j ∈ range (a+1), (1:ℝ) := sum_le_sum fun _ _ => pow_le_one₀ ht.le ht1
    _ ≤ _ := by rw [sum_const,card_range,nsmul_eq_mul,Nat.cast_add_one]; linarith

theorem contrast_bounds {a : ℕ} (ha : 8 ≤ a) {z t K : ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (ht : 0 < t) (ht1 : t ≤ 1)
    (hJ : 8 ≤ br t (a+1)) (hzJ : 1/4 ≤ z*br t (a+1)) (hk : z*br t (a+1) ≤ K) :
    (1/4718592000000)*(a:ℝ)^3 ≤ contrast a z t/2 ∧
      contrast a z t/2 ≤ (111024*K)*(a:ℝ)^3 := by
  have ha1 : 1 ≤ a := by omega
  have ha' : 1 ≤ (a:ℝ) := by exact_mod_cast ha1
  have hj : 1 ≤ br t (a+1) := by linarith
  have hk0 : 0 ≤ K := by linarith
  unfold contrast
  constructor
  · have h := coercive ha hz hz2 zero_lt_one le_rfl ht ht1 (ε:=1) zero_lt_one
      (by simp) hJ hzJ (-(a:ℝ)/2) 1 (1/2)
    linarith only [h,mul_nonneg (Nat.cast_nonneg (α:=ℝ) a)
      (add_nonneg (sq_nonneg (-(a:ℝ)/2)) (sq_nonneg (br t (a+1)*(1/2))))]
  · have h := upper ha1 hz hz2 zero_lt_one le_rfl ht ht1 hj hk (-(a:ℝ)/2) 1 (1/2)
    have hd : span a (br t (a+1)) (-(a:ℝ)/2) 1 (1/2) ≤ 3*(a:ℝ) := by
      unfold span
      rw [abs_div,abs_neg,abs_of_nonneg (Nat.cast_nonneg _),abs_two,abs_one,
        abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)]
      linarith only [width_upper ha1 ht ht1,Nat.cast_nonneg (α:=ℝ) a]
    have hq := pow_le_pow_left₀ (span_nonneg a (zero_le_one.trans hj) _ _ _) hd 2
    have hu := mul_le_mul
      (mul_le_mul_of_nonneg_right (show (a:ℝ)+1 ≤ 2*a by linarith)
        (by positivity : 0 ≤ 12336*K)) hq (sq_nonneg _) (by positivity)
    linarith only [h,hu]

theorem profile {K : ℝ} (hK : 0 < K) (D : ℝ) :
    ∃ δ : ℝ, 0 < δ ∧ ∀ a : ℕ, 8 ≤ a → ∀ z t L : ℝ, 0 < z → z ≤ 1/2 → 0 < t → t ≤ 1 →
      8 ≤ br t (a+1) → 1/4 ≤ z*br t (a+1) → z*br t (a+1) ≤ K →
      1 ≤ L → L^2 ≤ D*(a:ℝ)^3 →
      0 < total a z t ∧ total a z t * (δ*(L/(a:ℝ)^3)) ≤ model a z t L := by
  let c : ℝ := 1/4718592000000
  have hc : 0 < c := by unfold c; norm_num
  refine ⟨Real.exp (-(D/(4*c))) / (4*(111024*K)),by positivity,?_⟩
  intro a ha z t L hz hz2 ht ht1 hJ hzJ hk hL hD
  have hz1 : z < 1 := by linarith
  have hap : 0 < a := by omega
  have ha2 : 2 ≤ a := by omega
  have hA : 0 < (a:ℝ)^3 := by positivity
  obtain ⟨hl,hu⟩ := contrast_bounds ha hz hz2 ht ht1 hJ hzJ hk
  have hb := (mul_pos hc hA).trans_le hl
  have hm : 0 < EdgeProfile.mass a z t := plane_pos ha2 hz hz1 ht ht1 (mul_pos hz ht) le_rfl
  have ht0 : 0 < total a z t := by rw [total_eq]; positivity
  have hrel := relative hA hL hc (by positivity) hl hu hD
  refine ⟨ht0,(mul_le_mul_of_nonneg_left hrel ht0.le).trans ?_⟩
  rw [total_eq]
  simp only [mul_assoc]
  simpa only [mul_assoc] using model_lower ha2 hz hz1 ht ht1 (mul_pos hz ht) le_rfl L

end
end FixedRank.ScaleBox
