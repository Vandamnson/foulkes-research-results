import ManyEuler.Telescope
import ManyEuler.Encode
import CapSlice.Sum

/-! A finite Euler product estimate with separate scales for
every non-leading row. The same estimate applies to probe costs. -/
namespace FixedRank.ManyEuler
open Finset
noncomputable section
variable {d : ℕ}

def charge (D : Fin d → ℕ) (v : Slot d) : ℝ :=
  ∑ i, (v i:ℝ) / D i

theorem evaluate (D : Fin d → ℕ) (v : Slot d) :
    (∏ i, radius D i ^ v i) = Real.exp (-charge D v) := by
  simp only [radius,← Real.exp_nat_mul,← Real.exp_sum,charge,← sum_neg_distrib,
    neg_div,mul_neg,← mul_div_assoc,mul_one]

theorem charge_mono (D : Fin d → ℕ) {v w : Slot d} (h : v ≤ w) :
    charge D v ≤ charge D w :=
  sum_le_sum fun i _ => div_le_div_of_nonneg_right (Nat.cast_le.mpr (h i)) (Nat.cast_nonneg _)

theorem weight {D : Fin d → ℕ} (hD : ∀ i, 0 < D i) (a b : ℕ) (l : Shape d)
    {w : Slot d} (hw : tail l ≤ w) :
    (weightCount a b (d:=d) (fun i => l i) : ℝ) ≤
      ((a:ℝ)+1) * Real.exp (charge D w + 4*(volume D-1)) := by
  have h := (generating a b l (radius_pos D)).trans (rectangle hD a b)
  rw [evaluate] at h
  apply le_of_mul_le_mul_right _ (Real.exp_pos (-charge D (tail l)))
  refine h.trans ?_
  rw [mul_assoc,← Real.exp_add]
  exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (by linarith only [charge_mono D hw]))
    (by positivity)

theorem cap {D : Fin (d+1) → ℕ} (hD : ∀ i, 0 < D i) {t a k : ℕ} {l : Shape (d+1)}
    (hk : k ≤ tail l 0) (ht : tail l 0 ≤ k+t) :
    (CapSlice.cost a k l : ℝ) ≤ ((a:ℝ)+1) *
      Real.exp (charge D (Fin.cons t (fun i : Fin d => tail l i.succ)) + 4*(volume D-1)) := by
  let p := CapSlice.residual k (CapSlice.top (a+1) k l)
  change (weightCount a k p : ℝ) ≤ _
  by_cases hp : 0 < weightCount a k p
  · obtain ⟨u,_,_,hu⟩ := (weight_positive_iff a k p).mp hp
    rw [show p = fun i => (u.sum i : ℤ) from funext fun i => (hu i).symm]
    apply weight hD a k u.sum
    intro i
    cases i using Fin.cases with
    | zero =>
      have h₁ : tail u.sum 0 = tail l 0 - k := by
        apply Nat.cast_injective (R:=ℤ)
        rw [Nat.cast_sub hk]
        unfold tail
        rw [hu]
        simp [p,CapSlice.residual,CapSlice.top]
      rw [Fin.cons_zero,h₁]
      exact Nat.sub_le_iff_le_add.mpr (ht.trans_eq (Nat.add_comm k t))
    | succ i =>
      rw [Fin.cons_succ]
      apply le_of_eq
      apply Nat.cast_injective (R:=ℤ)
      unfold tail
      rw [hu]
      have hne : i.succ.succ ≠ (1 : Fin (d+2)) := by
        rw [← Fin.succ_zero_eq_one]
        exact fun h => Fin.succ_ne_zero i (Fin.succ_injective _ h)
      simp only [p,CapSlice.residual,CapSlice.top,Fin.succ_ne_zero,hne,ite_false,sub_zero]
  · rw [Nat.eq_zero_of_not_pos hp,Nat.cast_zero]
    positivity

end
end FixedRank.ManyEuler
