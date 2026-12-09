import WideEdge.Slopes

namespace FixedRank.LongEdge
open Finset Margin CompactEdge
noncomputable section

theorem endpoint {a : ℕ} (ha : 0 < a) {C z q : ℝ} (hc : 0 < C) (hz : 0 < z)
    (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1)
    (hr : (∑ i ∈ range (a+1), (i:ℝ)*(q^i*z / (1-q^i*z))) ≤ C*(a:ℝ)^2) :
    q^a*z ≤ 2*C/(1+2*C) := by
  have hqa1 : q^a ≤ 1 := pow_le_one₀ hq.le hq1
  have hx0 : 0 < q^a*z := mul_pos (pow_pos hq a) hz
  have hx1 : q^a*z < 1 :=
    (mul_le_mul_of_nonneg_right hqa1 hz.le).trans_lt (by linarith)
  have hd : (0:ℝ) < 1 - q^a*z := by linarith
  have hterm : ∀ i ∈ range (a+1),
      (i:ℝ)*(q^a*z/(1-q^a*z)) ≤ (i:ℝ)*(q^i*z/(1-q^i*z)) := by
    intro i hi
    have hia : i ≤ a := Nat.lt_succ_iff.mp (mem_range.mp hi)
    have h1 : q^a ≤ q^i := pow_le_pow_of_le_one hq.le hq1 hia
    have hqi1 : q^i ≤ 1 := pow_le_one₀ hq.le hq1
    have h2 : q^a*z ≤ q^i*z := mul_le_mul_of_nonneg_right h1 hz.le
    have h3 : q^i*z < 1 :=
      (mul_le_mul_of_nonneg_right hqi1 hz.le).trans_lt (by linarith)
    have hd1 : (0:ℝ) < 1 - q^i*z := by linarith
    exact mul_le_mul_of_nonneg_left
      (div_le_div₀ (by positivity) h2 hd1 (sub_le_sub_left h2 _)) (Nat.cast_nonneg _)
  have hsum : ∑ i ∈ range (a+1), (i:ℝ)*(q^a*z/(1-q^a*z))
      ≤ ∑ i ∈ range (a+1), (i:ℝ)*(q^i*z/(1-q^i*z)) := sum_le_sum hterm
  have htri : ∀ n : ℕ, ∑ i ∈ range (n+1), (i:ℝ) = (n:ℝ)*((n:ℝ)+1)/2 := by
    intro n
    induction n with
    | zero => simp
    | succ k ih =>
      rw [sum_range_succ, ih]
      push_cast
      ring
  rw [← sum_mul, htri a] at hsum
  have hu0 : 0 ≤ q^a*z/(1-q^a*z) := div_nonneg hx0.le hd.le
  have haR : (0:ℝ) < a := Nat.cast_pos.mpr ha
  have hmain : (a:ℝ)^2 * (q^a*z/(1-q^a*z)) ≤ (a:ℝ)^2 * (2*C) := by
    linarith only [mul_nonneg haR.le hu0, hsum, hr]
  have hu2C : q^a*z/(1-q^a*z) ≤ 2*C :=
    le_of_mul_le_mul_left hmain (pow_pos haR 2)
  rw [le_div_iff₀ (by linarith)]
  linarith only [(div_le_iff₀ hd).mp hu2C]

theorem end_bound {a : ℕ} (ha : 0 < a) {C z q t : ℝ} (hc : 0 < C) (hz : 0 < z)
    (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hr : tri a (fun i j => (i:ℝ)*weight z q t i j) ≤ C*(a:ℝ)^2) :
    q^a*z ≤ 2*C/(1+2*C) := by
  apply endpoint ha hc hz hz1 hq hq1
  refine le_trans ?_ hr
  conv_rhs => rw [tri,sum_range_succ']
  refine le_trans ?_ (le_add_of_nonneg_left (sum_nonneg fun j _ => sum_nonneg fun i _ => ?_))
  · simp only [weight,occ,pow_zero,mul_one,Nat.sub_zero]
    exact le_rfl
  · have hu := (mul_le_of_le_one_left (show 0 ≤ z*t^(j+1) by positivity)
      (pow_le_one₀ hq.le hq1 (n:=i))).trans ((mul_le_of_le_one_right hz.le
        (pow_le_one₀ ht.le ht1)).trans hz1.le)
    exact mul_nonneg (Nat.cast_nonneg _) (div_nonneg (by positivity) (sub_nonneg.mpr hu))

end
end FixedRank.LongEdge
