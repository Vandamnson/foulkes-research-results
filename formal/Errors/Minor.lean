import Layers.Gate
import Mathlib.Order.Fin.Basic

/-! Group a Weyl sum by its first two permutation values.  The relative
index of the second value is taken after deleting the first value.
The remaining columns form the shifted alternant of a partition of
width at most two. -/
namespace FixedRank.Errors
open Layers Equiv.Perm Finset
noncomputable section

variable {d : ℕ} (x : Fin (d+3)) (y : Fin (d+2)) (τ : Equiv.Perm (Fin (d+1)))

def minorPerm : Equiv.Perm (Fin (d+3)) :=
  decomposeFin'Symm x (decomposeFin'Symm y τ)

def minorIndex (i : Fin (d+1)) : Fin (d+3) := x.succAbove (y.succAbove i)

def minorShape : Shape d := fun i => i.val + 2 - (minorIndex x y i).val

@[simp] theorem minorPerm_zero : minorPerm x y τ 0 = x := rfl

@[simp] theorem minorPerm_one : minorPerm x y τ 1 = x.succAbove y := by
  rw [← Fin.succ_zero_eq_one]
  rfl

@[simp] theorem minorPerm_later (i : Fin (d+1)) :
    minorPerm x y τ i.succ.succ = minorIndex x y (τ i) := rfl

theorem minorPerm_sign :
    (sign (minorPerm x y τ) : ℤ) = (-1 : ℤ) ^ (x.val + y.val) * (sign τ : ℤ) := by
  simp only [minorPerm,sign_decomposeFin'Symm,Units.val_mul,Units.val_pow_eq_pow_val,
    Units.val_neg,Units.val_one,pow_add,mul_assoc]

theorem sum_minorPerm {R : Type*} [AddCommMonoid R] (f : Equiv.Perm (Fin (d+3)) → R) :
    ∑ σ, f σ = ∑ x : Fin (d+3), ∑ y : Fin (d+2), ∑ τ : Equiv.Perm (Fin (d+1)),
      f (minorPerm x y τ) := by
  rw [← Equiv.sum_comp (decomposeFin' (n:=d+1)).symm, Fintype.sum_prod_type]
  refine sum_congr rfl fun x _ => ?_
  rw [← Equiv.sum_comp (decomposeFin' (n:=d)).symm]
  exact Fintype.sum_prod_type _

theorem minorIndex_strict : StrictMono (minorIndex x y) :=
  (Fin.strictMono_succAbove x).comp (Fin.strictMono_succAbove y)

private theorem one_skip {r : ℕ} (z : Fin (r+1)) (i : Fin r) :
    i.val ≤ (z.succAbove i).val ∧ (z.succAbove i).val ≤ i.val + 1 := by
  rcases lt_or_ge i.castSucc z with h | h
  · rw [Fin.succAbove_of_castSucc_lt _ _ h, Fin.val_castSucc]
    omega
  · rw [Fin.succAbove_of_le_castSucc _ _ h, Fin.val_succ]
    omega

private theorem one_skip_gap {r : ℕ} (z : Fin (r+1)) {i j : Fin r} (h : i ≤ j) :
    (z.succAbove i).val + j.val ≤ (z.succAbove j).val + i.val := by
  rcases lt_or_ge i.castSucc z with hi | hi
  · rw [Fin.succAbove_of_castSucc_lt _ _ hi, Fin.val_castSucc]
    have := one_skip z j
    omega
  · have hj : z ≤ j.castSucc := hi.trans (Fin.castSucc_le_castSucc_iff.mpr h)
    rw [Fin.succAbove_of_le_castSucc _ _ hi, Fin.succAbove_of_le_castSucc _ _ hj,
      Fin.val_succ, Fin.val_succ]
    omega

theorem minorIndex_bounds (i : Fin (d+1)) :
    i.val ≤ (minorIndex x y i).val ∧ (minorIndex x y i).val ≤ i.val + 2 := by
  have := one_skip x (y.succAbove i)
  have := one_skip y i
  unfold minorIndex
  omega

theorem minorShape_add (i : Fin (d+1)) :
    minorShape x y i + (minorIndex x y i).val = i.val + 2 :=
  Nat.sub_add_cancel (minorIndex_bounds x y i).2

theorem minorShape_le_two (i : Fin (d+1)) : minorShape x y i ≤ 2 := by
  have := minorIndex_bounds x y i
  unfold minorShape
  omega

theorem minorShape_anti : Antitone (minorShape x y) := by
  intro i j hij
  have := one_skip_gap y hij
  have := one_skip_gap x ((Fin.strictMono_succAbove y).monotone hij)
  unfold minorShape minorIndex
  omega

private theorem sum_two (f : Fin (d+3) → ℕ) :
    ∑ i, f i = f 0 + (f 1 + ∑ i : Fin (d+1), f i.succ.succ) := by
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ (fun i : Fin (d+2) => f i.succ),
    Fin.succ_zero_eq_one]

theorem minorShape_mass : mass (minorShape x y) + 1 = x.val + (x.succAbove y).val := by
  have hs := Equiv.sum_comp (minorPerm x y 1) (fun i : Fin (d+3) => i.val)
  rw [sum_two, sum_two (fun i : Fin (d+3) => i.val)] at hs
  simp only [minorPerm_zero,minorPerm_one,minorPerm_later,one_apply,Fin.val_zero,Fin.val_one,
    Fin.val_succ] at hs
  have he := sum_congr (s₁:=univ) rfl (fun i _ => minorShape_add x y i)
  rw [sum_add_distrib] at he
  unfold mass
  simp only [Nat.add_assoc, Nat.reduceAdd] at hs
  omega

theorem minorShape_shift (i : Fin (d+1)) :
    shifted (minorShape x y) i = 2 - ((minorIndex x y i).val : ℤ) := by
  have := minorShape_add x y i
  unfold shifted
  omega

theorem accepts_minor_iff (n : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) :
    Accepts n l (minorPerm x y τ) s ↔
      mass (tail l) + s.card ≤ n + mass s.sum + x.val ∧
      s.sum 0 + 1 ≤ l 1 + (x.succAbove y).val ∧
      ∀ i : Fin (d+1), (s.sum i.succ : ℤ) ≤
        shifted (tail (tail l)) i - shifted (minorShape x y) (τ i) := by
  unfold Accepts
  rw [minorPerm_zero,Fin.forall_fin_succ,Fin.succ_zero_eq_one,minorPerm_one,Fin.val_one]
  refine and_congr_right fun _ => and_congr_right fun _ => forall_congr' fun i => ?_
  rw [minorPerm_later,minorShape_shift]
  simp only [shifted,tail,Fin.val_succ]
  omega

end
end FixedRank.Errors
