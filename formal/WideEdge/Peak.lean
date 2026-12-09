import Margin.Ternary

/-! A line of at most a fixed multiple of its length forces its first
geometric parameter away from one whenever a(1-q) stays bounded. -/
namespace FixedRank.WideEdge
open Finset Margin

private theorem ray {z q W : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (hqW : 1-q ≤ W) (k : ℕ) :
    1-z + (k:ℝ)*W ≤ (1-z)*Real.exp (W*(total q z k + k)) := by
  have hW := (sub_nonneg.mpr hq1).trans hqW
  have hz' := sub_pos.mpr hz1
  have hu (i : ℕ) : 0 ≤ q^i*z ∧ q^i*z < 1 :=
    ⟨mul_nonneg (pow_nonneg hq.le i) hz.le,
      (mul_le_of_le_one_left hz.le (pow_le_one₀ hq.le hq1)).trans_lt hz1⟩
  have hgap (i : ℕ) : 1-q^i*z ≤ 1-z + (i:ℝ)*W := by
    induction i with
    | zero => simp
    | succ i ih =>
      have h := mul_le_of_le_one_right (sub_nonneg.mpr hq1) (hu i).2.le
      rw [pow_succ', Nat.cast_add_one]
      linarith only [ih, h, hqW]
  induction k with
  | zero => simp [total]
  | succ k ih =>
    have hd := sub_pos.mpr (hu k).2
    have ho : 0 ≤ occ (q^k*z) := div_nonneg (hu k).1 hd.le
    have he : (1-q^k*z)*(occ (q^k*z)+1) = 1 := by
      rw [occ, div_add_one hd.ne', mul_div_cancel₀ _ hd.ne']
      ring
    have hm := mul_le_mul_of_nonneg_right (hgap k) (add_nonneg ho zero_le_one)
    rw [he] at hm
    have hs : total q z (k+1) = total q z k + occ (q^k*z) := by
      unfold total
      rw [sum_range_succ]
    rw [hs, Nat.cast_add_one,
      show total q z k + occ (q^k*z) + ((k:ℝ)+1) =
        (total q z k + k) + (occ (q^k*z)+1) by ring,
      mul_add, Real.exp_add, ← mul_assoc]
    apply le_trans _ (mul_le_mul_of_nonneg_right ih (Real.exp_pos _).le)
    apply le_trans _ (mul_le_mul_of_nonneg_left (Real.add_one_le_exp _)
      (add_nonneg hz'.le (mul_nonneg (Nat.cast_nonneg k) hW)))
    linarith only [mul_le_mul_of_nonneg_left hm hW]

theorem peak_bound {C B : ℝ} (hC : 0 < C) {a : ℕ} (ha : 1 ≤ a) {z q : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1)
    (hc : (a:ℝ)*(1-q) ≤ C) (ht : total q z (a+1) ≤ B*(a:ℝ)) :
    z ≤ 1-C/Real.exp ((B+1)*C) := by
  have hap : (0:ℝ) < a := Nat.cast_pos.mpr ha
  have hw : 1-q ≤ C/a := (le_div_iff₀ hap).mpr (by rwa [mul_comm])
  have hs : total q z a ≤ B*(a:ℝ) := by
    have hu : q^a*z < 1 :=
      (mul_le_of_le_one_left hz.le (pow_le_one₀ hq.le hq1)).trans_lt hz1
    have ho : 0 ≤ occ (q^a*z) :=
      div_nonneg (mul_nonneg (pow_nonneg hq.le a) hz.le) (sub_nonneg.mpr hu.le)
    unfold total at ht
    rw [sum_range_succ] at ht
    exact (le_add_of_nonneg_right ho).trans ht
  have hh := ray hz hz1 hq hq1 hw a
  rw [mul_div_cancel₀ _ hap.ne'] at hh
  have harg : C / a * (total q z a + a) ≤ (B+1)*C := by
    rw [div_mul_eq_mul_div, div_le_iff₀ hap]
    linarith only [mul_le_mul_of_nonneg_left hs hC.le]
  have h : C ≤ (1-z)*Real.exp ((B+1)*C) :=
    (le_add_of_nonneg_left (sub_nonneg.mpr hz1.le)).trans
      (hh.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr harg) (sub_nonneg.mpr hz1.le)))
  exact le_sub_comm.mp ((div_le_iff₀ (Real.exp_pos _)).mpr h)

theorem peak {B : ℝ} (hB : 0 < B) (C : ℝ) (hC : 0 < C) :
    ∃ ρ : ℝ, 0 < ρ ∧ ρ < 1 ∧ ∃ N : ℕ, ∀ a : ℕ, N ≤ a →
      ∀ z q : ℝ, 0 < z → z < 1 → 0 < q → q ≤ 1 →
      (a:ℝ)*(1-q) ≤ C → total q z (a+1) ≤ B*(a:ℝ) → z ≤ ρ := by
  have he : C < Real.exp ((B+1)*C) := by
    linarith only [Real.add_one_le_exp ((B+1)*C), mul_pos hB hC]
  refine ⟨1-C/Real.exp ((B+1)*C), sub_pos.mpr ((div_lt_one (Real.exp_pos _)).mpr he),
    sub_lt_self _ (div_pos hC (Real.exp_pos _)), 1, ?_⟩
  intro a ha z q hz hz1 hq hq1 hc ht
  exact peak_bound hC ha hz hz1 hq hq1 hc ht

end FixedRank.WideEdge
