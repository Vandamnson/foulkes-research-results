import Saddle.Triangle
import Saddle.Existence
import Saddle.Order
import Bulk.Family

/-! Existence of the actual rank-three saddles used in the uniformity test.
The demands are the three desired letter counts divided by the common degree. -/
namespace FixedRank.Saddle
open Finset
noncomputable section
variable {a B n : ℕ}

/-- The sum of the normalized responses is the total count. -/
theorem total_response (ha : 0 < a) (t : Fin n → ℝ) :
    (∑ i, response (weight (g := a)) t i) =
      ∑ x : Cell n a, occupation (cost weight t x) := by
  unfold response
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [← sum_mul, weight_sum ha, one_mul]

/-- A prescribed normalized response recovers the unnormalized first moment. -/
theorem power_response (ha : 0 < a) (t : Fin n → ℝ) (i : Fin n) :
    (∑ x : Cell n a, (power x i : ℝ) * occupation (cost weight t x)) =
      (a : ℝ) * response (weight (g := a)) t i := by
  have ha' : (a : ℝ) ≠ 0 := by exact_mod_cast ha.ne'
  rw [response, mul_sum]
  refine sum_congr rfl fun x _ => ?_
  rw [← mul_assoc, weight, mul_comm (a : ℝ) (_ / _), div_mul_cancel₀ _ ha']

/-- For every admissible pair, the count Ba and moments a², a are realized
by an interior geometric saddle with nonnegative slopes. -/
theorem exists_bulk_saddle (ha : B < a) (hB : 18 ≤ B) :
    ∃ u v w : ℝ, BulkCheck.Saddle a B u v w := by
  have ha0 : 0 < a := by omega
  have ha' : (1 : ℝ) < a := by exact_mod_cast (show 1 < a by omega)
  have hB' : (18 : ℝ) ≤ B := by exact_mod_cast hB
  let A := ((B : ℝ) - 1) * a - 1
  have hA : (a : ℝ) < A := by
    have h := mul_le_mul_of_nonneg_right (show (17 : ℝ) ≤ (B : ℝ) - 1 by linarith only [hB'])
      (Nat.cast_nonneg a : 0 ≤ (a : ℝ))
    dsimp only [A]
    linarith only [h, ha']
  let W : Fin 3 → ℝ := ![A, (a : ℝ), 1]
  have hW : ∀ i, 0 < W i := by
    intro i
    fin_cases i
    · exact lt_trans zero_lt_one (ha'.trans hA)
    · exact lt_trans zero_lt_one ha'
    · exact zero_lt_one
  obtain ⟨t, ht, hc, hr⟩ := exists_calibration (weight (g := a) (n := 3)) W
    weight_nonneg (weight_sum ha0) (weight_vertices ha0) hW
  have he (i : Fin 3) : response (weight (g := a)) t i = W i := by
    simpa only [response, occupation, mul_one_div] using hr i
  have h0 : response (weight (g := a)) t 0 = A := he 0
  have h1 : response (weight (g := a)) t 1 = (a : ℝ) := he 1
  have h2 : response (weight (g := a)) t 2 = 1 := he 2
  have ht1 : t 0 ≤ t 1 := le_of_response_lt t hc (by rw [h1, h0]; exact hA)
  have ht2 : t 0 ≤ t 2 := le_of_response_lt t hc (by rw [h2, h0]; exact ha'.trans hA)
  let v := (t 1 - t 0) / (a : ℝ)
  let w := (t 2 - t 0) / (a : ℝ)
  have hv : 0 ≤ v := div_nonneg (sub_nonneg.mpr ht1) (Nat.cast_nonneg _)
  have hw : 0 ≤ w := div_nonneg (sub_nonneg.mpr ht2) (Nat.cast_nonneg _)
  have hocc (x : Cell 3 a) : BulkCheck.occ (t 0) v w (power x 1) (power x 2) =
      occupation (cost weight t x) := (triangle_occ ha0 t x).symm
  refine ⟨t 0, v, w, ht 0, hv, hw, ?_, ?_, ?_⟩
  · rw [← triangle_sum]
    simp_rw [hocc]
    rw [← total_response ha0 t, Fin.sum_univ_three, h0, h1, h2]
    dsimp only [A]
    ring
  · rw [← triangle_sum]
    simp_rw [hocc]
    rw [power_response ha0 t 1, h1, pow_two]
  · have hthird := triangle_sum a (fun i k => (k : ℝ) * BulkCheck.occ (t 0) v w i k)
    have hline : BulkCheck.line a (fun i k => (k : ℝ) * BulkCheck.occ (t 0) v w i k) = 0 := by
      simp [BulkCheck.line]
    rw [hline, zero_add] at hthird
    rw [← hthird]
    simp_rw [hocc]
    rw [power_response ha0 t 2, h2, mul_one]

theorem exists_cost_lower (ha : B < a) (hB : 18 ≤ B) :
    ∃ u v w : ℝ, BulkCheck.Saddle a B u v w ∧ 1/8 < (a : ℝ)*v := by
  obtain ⟨u,v,w,s⟩ := exists_bulk_saddle ha hB
  exact ⟨u,v,w,s,s.cost_lower (by omega) hB⟩

theorem exists_repaired (ha : B < a) (hB : 24 ≤ B) :
    ∃ u v w : ℝ, BulkCheck.Saddle a B u v w ∧
      (B : ℝ)*u ≤ 4 ∧ 1/6 ≤ (a : ℝ)*v ∧ (a : ℝ)*v ≤ 3 := by
  obtain ⟨u,v,w,s⟩ := exists_bulk_saddle ha (by omega)
  exact ⟨u,v,w,s,s.repaired (by omega) hB⟩

end
end FixedRank.Saddle
