import Concentration.Events
import Tilt.Brackets

/-! The weight over one label is a finite geometric sum. Labels
above the ceiling contribute zero, and the unmarked label contributes
the full geometric sum. -/
namespace FixedRank.Concentration
open Finset Tilt
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

private def piece (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) (i : Option ι) : ℝ :=
  (if deg t i ≤ g then amp x i else 0) * br q (g-deg t i+1)

omit [Fintype ι] [DecidableEq ι] in
private theorem line_sum (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) (i : Option ι) :
    (∑ j : Fin (g-deg t i+1), cellWeight g q x t ⟨i,j⟩) = piece g q x t i := by
  change (∑ j : Fin (g-deg t i+1), (if deg t i ≤ g then amp x i else 0) * q^j.val) = _
  unfold piece
  rw [← mul_sum, br, Fin.sum_univ_eq_sum_range (fun j => q^j)]

omit [DecidableEq ι] in
private theorem select_lines (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ)
    (P : Option ι → Prop) [DecidablePred P] :
    (∑ z : Cells g t with P z.1, cellWeight g q x t z) =
      ∑ i : Option ι with P i, piece g q x t i := by
  simp only [sum_filter]
  rw [Fintype.sum_sigma]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : P i
  · simpa only [ite_eq_left hi] using line_sum g q x t i
  · simp [hi]

theorem unit_weight (g : ℕ) (q : ℝ) (x : ι → ℝ) (t : ι → ℕ) (u : ι)
    (hu : t u = 1) (hg : 0 < g) :
    (∑ z ∈ unitSet g t u, cellWeight g q x t z) = x u * br q g := by
  have hf : (univ.filter (fun i : Option ι => i = some u)) = {some u} := by
    ext i
    simp
  rw [unitSet, select_lines g q x t (fun i => i = some u), hf, sum_singleton]
  have hh : deg t (some u) = 1 := hu
  have hg' : 1 ≤ g := by omega
  rw [piece,hh,ite_eq_left hg',Nat.sub_add_cancel hg']
  rfl

omit [Fintype ι] [DecidableEq ι] in
private theorem piece_some_le (g : ℕ) {q : ℝ} (hq : 0 < q)
    (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (t : ι → ℕ) (i : ι) :
    piece g q x t (some i) ≤ br q (g+1) * x i := by
  change (if t i ≤ g then x i else 0) * br q (g-t i+1) ≤ br q (g+1)*x i
  split
  · rw [mul_comm (br q (g+1))]
    exact mul_le_mul_of_nonneg_left (br_mono hq (by omega)) (hx i)
  · rw [zero_mul]
    exact mul_nonneg (br_pos hq (Nat.succ_pos g)).le (hx i)

omit [DecidableEq ι] in
theorem total_weight_le (g : ℕ) {q : ℝ} (hq : 0 < q) (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i)
    (t : ι → ℕ) :
    (∑ z : Cells g t, cellWeight g q x t z) ≤ br q (g+1) * (1 + ∑ i, x i) := by
  have he : (∑ z : Cells g t, cellWeight g q x t z) = ∑ i, piece g q x t i := by
    rw [Fintype.sum_sigma]
    exact sum_congr rfl fun i _ => line_sum g q x t i
  have hn : piece g q x t none = br q (g+1) := by simp [piece,deg,amp,Option.elim']
  rw [he, Fintype.sum_option, hn, mul_add, mul_one, mul_sum]
  exact add_le_add_right (sum_le_sum (fun i _ => piece_some_le g hq x hx t i)) _

omit [DecidableEq ι] in
theorem high_weight_le (g : ℕ) {q : ℝ} (hq : 0 < q) (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i)
    (t : ι → ℕ) (h : ℕ) :
    (∑ z ∈ highSet g t h, cellWeight g q x t z) ≤
      br q (g+1) * ∑ i : ι with h < t i, x i := by
  rw [highSet, select_lines g q x t (fun i => h < deg t i), sum_filter, Fintype.sum_option]
  have hn : ¬h < deg t none := Nat.not_lt_zero h
  rw [ite_eq_right hn, zero_add]
  change (∑ i : ι, if h < t i then piece g q x t (some i) else 0) ≤ _
  rw [← sum_filter, mul_sum]
  exact sum_le_sum fun i _ => piece_some_le g hq x hx t i

end
end FixedRank.Concentration
