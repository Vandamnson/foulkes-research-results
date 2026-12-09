import FixedRank.Words
import Mathlib.Data.Fintype.Pi
import Mathlib.Basic.Complex.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! The real part of the standard Hermitian form on the tensor word basis.
Replacing a single letter gives the adjoint identity for matrix units. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
open scoped ComplexConjugate
variable {d : ℕ} {α : Type*} [Fintype α] [DecidableEq α]

def B (f g : Space α d) : ℝ := ∑ w, (conj (f w) * g w).re

private theorem pair_symm (x y : ℂ) : (conj x * y).re = (conj y * x).re := by
  simp only [Complex.mul_re, Complex.conj_re, Complex.conj_im]
  ring

theorem B_symm (f g : Space α d) : B f g = B g f :=
  sum_congr rfl fun _ _ => pair_symm _ _

theorem B_add (f g h : Space α d) : B f (g + h) = B f g + B f h := by
  simp only [B, Pi.add_apply, mul_add, Complex.add_re, sum_add_distrib]

theorem B_scale (f g : Space α d) (n : ℤ) :
    B f ((n : ℂ) • g) = (n : ℝ) * B f g := by
  simp only [B, Pi.smul_apply, smul_eq_mul, mul_sum]
  apply sum_congr rfl
  intro w _
  rw [mul_left_comm, Complex.mul_re (n : ℂ), Complex.intCast_re,
    Complex.intCast_im, zero_mul, sub_zero]

theorem B_positive (f : Space α d) (hf : f ≠ 0) : 0 < B f f := by
  obtain ⟨w, hw⟩ := Function.ne_iff.mp hf
  simp only [B, ← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re]
  exact sum_pos' (fun _ _ => Complex.normSq_nonneg _)
    ⟨w, mem_univ _, Complex.normSq_pos.mpr hw⟩

private theorem re_mul_ite (x y : ℂ) (p : Prop) [Decidable p] :
    (x * (if p then y else 0)).re = if p then (x * y).re else 0 := by
  split <;> simp

theorem B_adjoint (i j : Ix d) (f g : Space α d) :
    B f (E i j g) = B (E j i f) g := by
  rw [B_symm (E j i f) g]
  simp only [B, E_apply, mul_sum, Complex.re_sum]
  rw [sum_comm]
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro s _
  simp only [re_mul_ite, ← sum_filter]
  refine sum_bij' (fun w _ => Function.update w s j) (fun w _ => Function.update w s i)
    ?_ ?_ ?_ ?_ ?_
  · intro w _
    simp
  · intro w _
    simp
  · intro w hw
    rw [Function.update_idem, Function.update_eq_self_iff]
    exact (mem_filter.mp hw).2.symm
  · intro w hw
    rw [Function.update_idem, Function.update_eq_self_iff]
    exact (mem_filter.mp hw).2.symm
  · intro w hw
    have hwi : Function.update w s i = w :=
      Function.update_eq_self_iff.mpr (mem_filter.mp hw).2.symm
    rw [Function.update_idem, hwi]
    exact pair_symm _ _

def wordForm (A : Action d (Space α d)) (h : ∀ i j, A.E i j = E i j) : A.PositiveForm where
  B := B
  symm := B_symm
  add := B_add
  scale := B_scale
  positive := B_positive
  adjoint := by
    intro i j f g
    rw [h, h]
    exact B_adjoint i j f g

end
end FixedRank.Radial.Words
