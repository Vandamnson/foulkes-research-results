import Tilt.Scale
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Algebra.Ring.GeomSum
import Mathlib.Tactic.FieldSimp

/-! A finite count-to-shell inequality. The distinguished line pays the
count shift. Every other line gives a positive quadratic contribution.
Short lines incur an explicit loss depending on their missing lengths. -/
namespace FixedRank.Margin
open Finset Tilt
noncomputable section

def occ (u : ℝ) : ℝ := u / (1 - u)

def total (q u : ℝ) (h : ℕ) : ℝ := ∑ i ∈ range h, occ (q ^ i * u)

def rate (q : ℝ) (a : ℕ) : ℝ := q ^ a / br q a

theorem rate_pos {q : ℝ} {a : ℕ} (ha : 0 < a) (hq : 0 < q) :
    0 < rate q a := div_pos (pow_pos hq a) (br_pos hq ha)

theorem rate_le {q : ℝ} {a : ℕ} (ha : 0 < a) (hq : 0 < q) (hq1 : q ≤ 1) :
    rate q a ≤ 1 / (a : ℝ) := by
  rw [rate, div_le_div_iff₀ (br_pos hq ha) (by positivity : (0 : ℝ) < a), one_mul,
    mul_comm]
  exact br_lower hq hq1 a

private theorem rate_mul {q : ℝ} {a : ℕ} (ha : 0 < a) (hq : 0 < q) :
    (1 - q ^ a) * rate q a = q ^ a * (1 - q) := by
  have hb := br_pos hq ha
  have he : br q a * (1 - q) = 1 - q ^ a := geom_sum_mul_neg q a
  rw [← he, rate]
  field_simp

private theorem cross_bounds {x u : ℝ} (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (hu : 0 ≤ u) (hu1 : u < 1) : 0 ≤ x * u ∧ x * u < 1 :=
  ⟨mul_nonneg hx hu, lt_of_le_of_lt (mul_le_of_le_one_left hu hx1) hu1⟩

private theorem step {q x : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hx : 0 ≤ x) (hx1 : x < 1) :
    Real.log (1 - q * x) - Real.log (1 - x) ≤ (1 - q) * occ x := by
  have h := sub_pos.mpr (cross_bounds hq.le hq1 hx hx1).2
  have h' := sub_pos.mpr hx1
  have hlog := Real.log_le_sub_one_of_pos (div_pos h h')
  rw [Real.log_div h.ne' h'.ne'] at hlog
  refine hlog.trans_eq ?_
  unfold occ
  field_simp
  ring

private theorem telescopes {q u : ℝ} (hq : 0 < q) (hq1 : q ≤ 1)
    (hu : 0 ≤ u) (hu1 : u < 1) (a : ℕ) :
    Real.log (1 - q ^ a * u) - Real.log (1 - u) ≤ (1 - q) * total q u a := by
  induction a with
  | zero => simp [total]
  | succ a ih =>
    have hh := cross_bounds (pow_nonneg hq.le a) (pow_le_one₀ hq.le hq1) hu hu1
    have hs := step hq hq1 hh.1 hh.2
    have ht : total q u (a + 1) = total q u a + occ (q ^ a * u) := by
      unfold total
      rw [sum_range_succ]
    rw [ht, pow_succ', mul_assoc]
    linarith only [ih, hs]

private theorem jensen {E u : ℝ} (hE : 0 ≤ E) (hE1 : E ≤ 1)
    (hu : 0 ≤ u) (hu1 : u < 1) :
    E * (1 - E) * u ^ 2 / 2 ≤ Real.log (1 - E * u) - E * Real.log (1 - u) := by
  have hp := cross_bounds hE hE1 hu hu1
  have h₁ := Real.hasSum_pow_div_log_of_abs_lt_one (show |u| < 1 by
    rwa [abs_of_nonneg hu])
  have h₂ := Real.hasSum_pow_div_log_of_abs_lt_one (show |E * u| < 1 by
    rw [abs_of_nonneg hp.1]
    exact hp.2)
  have hh := (h₁.mul_left E).sub h₂
  have hl := le_hasSum hh 1 (by
    intro n _
    change 0 ≤ E * (u ^ (n+1) / ((n : ℝ)+1)) - (E*u) ^ (n+1) / ((n : ℝ)+1)
    rw [sub_nonneg, mul_pow, ← mul_div_assoc]
    exact div_le_div_of_nonneg_right
      (mul_le_mul_of_nonneg_right
        (by simpa using pow_le_pow_of_le_one hE hE1 (show 1 ≤ n+1 by omega))
        (pow_nonneg hu _)) (by positivity))
  change E * (u ^ (1 + 1 : ℕ) / ((↑(1 : ℕ) : ℝ) + 1)) -
    (E * u) ^ (1 + 1 : ℕ) / ((↑(1 : ℕ) : ℝ) + 1) ≤
    E * (-Real.log (1 - u)) - (-Real.log (1 - E * u)) at hl
  norm_num at hl
  linarith only [hl]

private theorem flat {u : ℝ} (hu : 0 ≤ u) (hu1 : u < 1) :
    u ^ 2 / 2 ≤ Real.log (1 - u) + occ u := by
  have h₁ := (hasSum_geometric_of_lt_one hu hu1).mul_left u
  have h₂ := Real.hasSum_pow_div_log_of_abs_lt_one (show |u| < 1 by
    rwa [abs_of_nonneg hu])
  have hl := le_hasSum (h₁.sub h₂) 1 (by
    intro n _
    change 0 ≤ u * u ^ n - u ^ (n+1) / ((n : ℝ)+1)
    rw [sub_nonneg, ← pow_succ']
    exact div_le_self (pow_nonneg hu _) (by simp))
  change u * u ^ 1 - u ^ (1 + 1 : ℕ) / ((↑(1 : ℕ) : ℝ) + 1) ≤
    u * (1 - u)⁻¹ - (-Real.log (1 - u)) at hl
  norm_num at hl
  rw [occ, div_eq_mul_inv u (1 - u)]
  linarith only [hl]

private theorem flat_rate {a : ℕ} (ha : 0 < a) (u : ℝ) :
    rate 1 a * total 1 u a = occ u ∧ rate 1 a * (a : ℝ) = 1 := by
  have hap : (0 : ℝ) < a := by exact_mod_cast ha
  simp only [total, rate, br, one_pow, one_mul, sum_const, card_range, nsmul_eq_mul, mul_one]
  constructor <;> field_simp

theorem line {a : ℕ} {q u : ℝ} (ha : 0 < a) (hq : 0 < q) (hq1 : q ≤ 1)
    (hu : 0 ≤ u) (hu1 : u < 1) :
    q ^ a / 2 * u ^ 2 ≤ Real.log (1 - q ^ a * u) + rate q a * total q u a := by
  rcases hq1.eq_or_lt with h | h
  · subst q
    rw [one_pow, one_mul, (flat_rate ha u).1]
    linarith only [flat hu hu1]
  have hE : q ^ a < 1 := pow_lt_one₀ hq.le h ha.ne'
  have hj := jensen (pow_nonneg hq.le a) hE.le hu hu1
  have ht := mul_le_mul_of_nonneg_left (telescopes hq h.le hu hu1 a) (pow_nonneg hq.le a)
  have hr := congrArg (fun x : ℝ => x * total q u a) (rate_mul ha hq)
  apply (mul_le_mul_iff_right₀ (sub_pos.mpr hE)).mp
  linarith only [hj, ht, hr]

private theorem weighted {E z : ℝ} (hE : 0 < E) (hE1 : E ≤ 1)
    (hz : 0 < z) (hz1 : z < 1) :
    0 ≤ (1 - E) * (Real.log (1 - E * z) - Real.log z) +
      E * (Real.log (1 - E * z) - Real.log (1 - z) + Real.log E) := by
  have hp := sub_pos.mpr (cross_bounds hE.le hE1 hz.le hz1).2
  have hz' := sub_pos.mpr hz1
  have h₁ := Real.log_le_sub_one_of_pos (div_pos hz hp)
  have h₂ := Real.log_le_sub_one_of_pos (div_pos hz' (mul_pos hE hp))
  rw [Real.log_div hz.ne' hp.ne'] at h₁
  rw [Real.log_div hz'.ne' (mul_pos hE hp).ne', Real.log_mul hE.ne' hp.ne'] at h₂
  have he : (1 - E) * (z / (1 - E * z) - 1) +
      E * ((1 - z) / (E * (1 - E * z)) - 1) = 0 := by
    field_simp
    ring
  linarith only [mul_le_mul_of_nonneg_left h₁ (sub_nonneg.mpr hE1),
    mul_le_mul_of_nonneg_left h₂ hE.le, he]

theorem base_line {a : ℕ} {q z : ℝ} (ha : 0 < a) (hq : 0 < q) (hq1 : q ≤ 1)
    (hz : 0 < z) (hz1 : z < 1) :
    Real.log z + rate q a * (a : ℝ) ≤ Real.log (1 - q ^ a * z) + rate q a * total q z a := by
  rcases hq1.eq_or_lt with h | h
  · subst q
    rw [one_pow, one_mul, (flat_rate ha z).1, (flat_rate ha z).2]
    have hl := Real.log_le_sub_one_of_pos (div_pos hz (sub_pos.mpr hz1))
    rw [Real.log_div hz.ne' (sub_pos.mpr hz1).ne'] at hl
    unfold occ
    linarith only [hl]
  have hE : q ^ a < 1 := pow_lt_one₀ hq.le h ha.ne'
  have hw := weighted (pow_pos hq a) hE.le hz hz1
  have ht := mul_le_mul_of_nonneg_left (telescopes hq h.le hz.le hz1 a) (pow_nonneg hq.le a)
  have hl : Real.log (q ^ a) ≤ (a : ℝ) * (q - 1) := by
    rw [Real.log_pow]
    exact mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos hq) (by positivity)
  have hr := congrArg (fun x : ℝ => x * (total q z a - (a : ℝ))) (rate_mul ha hq)
  apply (mul_le_mul_iff_right₀ (sub_pos.mpr hE)).mp
  linarith only [hw, ht, hr, mul_le_mul_of_nonneg_left hl (pow_nonneg hq.le a)]

/-- Changing a line length costs at most the number of missing points times
the maximal one-step increase. Longer lines only help. -/
theorem change_length {q u r : ℝ} (hq : 0 < q) (hq1 : q ≤ 1)
    (hu : 0 ≤ u) (hu1 : u < 1) (hr : 0 ≤ r) (a h : ℕ) :
    Real.log (1 - q ^ a * u) + r * total q u a ≤
      Real.log (1 - q ^ h * u) + r * total q u h +
      (r + (1 - q)) * (((a - h : ℕ) : ℝ) * occ u) := by
  let F (i : ℕ) := Real.log (1 - q ^ i * u) + r * total q u i
  let K := (r + (1 - q)) * occ u
  have hs : ∀ i : ℕ, F i ≤ F (i + 1) ∧ F (i + 1) ≤ F i + K := by
    intro i
    have hpow := pow_le_one₀ hq.le hq1 (n := i)
    have hx := cross_bounds (pow_nonneg hq.le i) hpow hu hu1
    have hxo : 0 ≤ occ (q ^ i * u) := div_nonneg hx.1 (sub_nonneg.mpr hx.2.le)
    have hxu : occ (q ^ i * u) ≤ occ u := by
      rw [occ, occ, div_le_div_iff₀ (sub_pos.mpr hx.2) (sub_pos.mpr hu1)]
      linarith only [mul_le_of_le_one_left hu hpow]
    have ht : total q u (i + 1) = total q u i + occ (q ^ i * u) := by
      unfold total
      rw [sum_range_succ]
    have hl := Real.log_le_log (sub_pos.mpr hx.2)
      (sub_le_sub_left (mul_le_of_le_one_left hx.1 hq1) 1)
    have hupp := step hq hq1 hx.1 hx.2
    dsimp only [F, K]
    rw [ht, pow_succ', mul_assoc q]
    constructor
    · linarith only [hl, mul_nonneg hr hxo]
    · linarith only [hupp, mul_le_mul_of_nonneg_left hxu
        (add_nonneg hr (sub_nonneg.mpr hq1))]
  rcases le_total a h with hah | hha
  · rw [Nat.sub_eq_zero_of_le hah, Nat.cast_zero, zero_mul, mul_zero, add_zero]
    exact (monotone_nat_of_le_succ (f := F) (fun i => (hs i).1)) hah
  · have hm : Monotone (fun i : ℕ => (i : ℝ) * K - F i) := by
      apply monotone_nat_of_le_succ
      intro i
      rw [Nat.cast_add, Nat.cast_one]
      linarith only [(hs i).2]
    have hh := hm hha
    rw [Nat.cast_sub hha]
    dsimp only [F, K] at hh
    linarith only [hh]

/-- A special line indexed by o absorbs the change in count. The remaining
lines supply the margin even when some lengths are zero. -/
theorem lines {ι : Type*} [DecidableEq ι] {a : ℕ} {q : ℝ}
    (ha : 0 < a) (hq : 0 < q) (hq1 : q ≤ 1)
    (S : Finset ι) (o : ι) (ho : o ∈ S) (u : ι → ℝ) (h : ι → ℕ)
    (hu : ∀ j ∈ S, 0 ≤ u j ∧ u j < 1) (hz : 0 < u o) (hh : a ≤ h o) :
    q ^ a / 2 * (∑ j ∈ S.erase o, (u j) ^ 2) ≤
      (∑ j ∈ S, Real.log (1 - q ^ (h j) * u j)) - Real.log (u o) +
      rate q a * ((∑ j ∈ S, total q (u j) (h j)) - (a : ℝ)) +
      (rate q a + (1 - q)) * ∑ j ∈ S, ((a - h j : ℕ) : ℝ) * occ (u j) := by
  let F (j : ι) := Real.log (1 - q ^ (h j) * u j) + rate q a * total q (u j) (h j) +
    (rate q a + (1 - q)) * (((a - h j : ℕ) : ℝ) * occ (u j))
  have hch (j : ι) (hj : j ∈ S) :
      Real.log (1 - q ^ a * u j) + rate q a * total q (u j) a ≤ F j :=
    change_length hq hq1 (hu j hj).1 (hu j hj).2 (rate_pos ha hq).le a (h j)
  have hbase : Real.log (u o) + rate q a * (a : ℝ) ≤ F o := by
    have he := base_line ha hq hq1 hz (hu o ho).2
    have hc := hch o ho
    dsimp only [F] at hc ⊢
    rw [Nat.sub_eq_zero_of_le hh, Nat.cast_zero, zero_mul, mul_zero, add_zero] at hc ⊢
    exact he.trans hc
  have hsum : q ^ a / 2 * (∑ j ∈ S.erase o, (u j) ^ 2) ≤ ∑ j ∈ S.erase o, F j := by
    rw [mul_sum]
    refine sum_le_sum fun j hj => ?_
    have hj' := (mem_erase.mp hj).2
    exact (line ha hq hq1 (hu j hj').1 (hu j hj').2).trans (hch j hj')
  have hmain := add_le_add hsum hbase
  rw [sum_erase_add _ _ ho] at hmain
  dsimp only [F] at hmain
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum] at hmain
  linarith only [hmain]

end
end FixedRank.Margin
