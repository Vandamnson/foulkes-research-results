import Extraction.Poisson
import Mathlib.Analysis.SpecialFunctions.Exp

/-! Exact signed sum of products of independent Poisson masses with
permutation shifts. A shift that gives a negative count has mass zero. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
variable {n : ℕ}

def poissonEntry (ω : Fin n → ℕ) (i j : Fin n) : ℝ :=
  if i.val ≤ ω i + j.val then
    Real.exp (-(ω i : ℝ)) * (ω i : ℝ) ^ (ω i + j.val - i.val) /
      ((ω i + j.val - i.val).factorial : ℝ)
  else 0

def poissonShift (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) : ℝ :=
  ∏ i, poissonEntry ω i (σ i)

def poissonRatio (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) : ℝ :=
  ∏ i, (ω i : ℝ) ^ i.val / (ω i : ℝ) ^ (σ i).val

theorem poissonRatio_eq_div (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) :
    poissonRatio ω σ =
      (∏ i, (ω i : ℝ) ^ i.val) / (∏ i, (ω i : ℝ) ^ (σ i).val) :=
  prod_div_distrib _ _

theorem poisson_row_cancel (ω : Fin n → ℕ) (hp : ∀ i, 0 < ω i) (i j : Fin n) :
    ((ω i : ℝ) ^ i.val / (ω i : ℝ) ^ j.val) * poissonEntry ω i j =
    poissonMatrix ω i j * (Real.exp (-(ω i : ℝ)) * (ω i : ℝ) ^ ω i) := by
  by_cases hi : i.val ≤ ω i + j.val
  · have hi' : i.val + (ω i + j.val - i.val) = ω i + j.val := by omega
    have hx : 0 < (ω i : ℝ) := by exact_mod_cast hp i
    have he : ((ω i : ℝ) ^ i.val / (ω i : ℝ) ^ j.val) *
        (ω i : ℝ) ^ (ω i + j.val - i.val) = (ω i : ℝ) ^ ω i := by
      rw [div_mul_eq_mul_div, div_eq_iff (pow_ne_zero _ hx.ne'),
        ← pow_add, ← pow_add, hi']
    rw [poissonEntry, ite_eq_left hi, poissonMatrix, ite_eq_left hi]
    calc
      _ = Real.exp (-(ω i : ℝ)) * (((ω i : ℝ) ^ i.val / (ω i : ℝ) ^ j.val) *
          (ω i : ℝ) ^ (ω i + j.val - i.val)) /
          ((ω i + j.val - i.val).factorial : ℝ) := by
        simp only [div_eq_mul_inv]
        ac_rfl
      _ = _ := by
        rw [he]
        simp only [div_eq_mul_inv, one_mul]
        ac_rfl
  · simp [poissonEntry, poissonMatrix, hi]

theorem poisson_shift_cancel (ω : Fin n → ℕ) (hp : ∀ i, 0 < ω i)
    (σ : Equiv.Perm (Fin n)) :
    poissonRatio ω σ * poissonShift ω σ =
    (∏ i, poissonMatrix ω i (σ i)) * (∏ i, Real.exp (-(ω i : ℝ)) * (ω i : ℝ) ^ ω i) := by
  unfold poissonRatio poissonShift
  rw [← prod_mul_distrib, ← prod_mul_distrib]
  exact prod_congr rfl fun i _ => poisson_row_cancel ω hp i (σ i)

theorem poisson_signed_sum (ω : Fin n → ℕ) (hp : ∀ i, 0 < ω i) :
    (∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) *
      poissonRatio ω σ * poissonShift ω σ) =
    (poissonMatrix ω).det * (∏ i, Real.exp (-(ω i : ℝ)) * (ω i : ℝ) ^ ω i) := by
  have hd : (poissonMatrix ω).det = ∑ σ : Equiv.Perm (Fin n),
      ((Equiv.Perm.sign σ : ℤ) : ℝ) * ∏ i, poissonMatrix ω i (σ i) :=
    (Matrix.det_transpose (poissonMatrix ω)).symm.trans (Matrix.det_apply' _)
  rw [hd, sum_mul]
  refine sum_congr rfl fun σ _ => ?_
  rw [mul_assoc, poisson_shift_cancel ω hp σ, ← mul_assoc]

theorem poisson_signed_pos (ω : Fin n → ℕ) (hω : Antitone ω) (hp : ∀ i, 0 < ω i) :
    0 < ∑ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) *
      poissonRatio ω σ * poissonShift ω σ := by
  rw [poisson_signed_sum ω hp]
  apply mul_pos (poisson_det_pos ω hω)
  exact prod_pos fun i _ => mul_pos (Real.exp_pos _) (pow_pos (by exact_mod_cast hp i) _)

end
end FixedRank.Extraction
