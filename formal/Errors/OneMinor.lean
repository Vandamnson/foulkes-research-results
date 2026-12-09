import Layers.TwoTerms
import Errors.Minor

/-! Ordinary and charged sums have the same one-column transverse
alternant.  Only the scalar constraint changes. -/
namespace FixedRank.Errors
open Layers Equiv.Perm Finset
noncomputable section

variable {d : ℕ}

def singleShape (x : Fin (d+2)) : Shape d := fun i => i.val + 1 - (x.succAbove i).val

theorem singleShape_eq (x : Fin (d+2)) : singleShape x = minorShape 0 x := by
  funext i
  have h := minorShape_add 0 x i
  rw [minorIndex,Fin.zero_succAbove,Fin.val_succ] at h
  unfold singleShape
  omega

theorem singleShape_anti (x : Fin (d+2)) : Antitone (singleShape x) := by
  rw [singleShape_eq]
  exact minorShape_anti _ _

theorem singleShape_mass (x : Fin (d+2)) : mass (singleShape x) = x.val := by
  rw [singleShape_eq]
  have h := minorShape_mass 0 x
  rw [Fin.val_zero, Fin.zero_succAbove, Fin.val_succ] at h
  omega

theorem singleShape_shift (x : Fin (d+2)) (i : Fin (d+1)) :
    shifted (singleShape x) i = 1 - ((x.succAbove i).val : ℤ) := by
  rw [singleShape_eq,minorShape_shift,minorIndex,Fin.zero_succAbove,Fin.val_succ]
  omega

private theorem one_group (P : Equiv.Perm (Fin (d+2)) → Prop) [DecidablePred P]
    (C : Fin (d+2) → Prop) [DecidablePred C] (p : Exponent d)
    (h : ∀ x τ, P (decomposeFin'Symm x τ) ↔ C x ∧ p = shifted (singleShape x) ∘ τ) :
    (∑ σ, if P σ then (sign σ : ℤ) else 0) =
      ∑ x : Fin (d+2), if C x then (-1 : ℤ)^x.val * numerator (singleShape x) p else 0 := by
  rw [← Equiv.sum_comp (decomposeFin' (n:=d)).symm,Fintype.sum_prod_type]
  refine sum_congr rfl fun x _ => ?_
  by_cases hc : C x
  · rw [ite_eq_left hc,numerator,mul_sum]
    refine sum_congr rfl fun τ _ => ?_
    simp only [decomposeFin'_symm,h,hc,true_and,sign_decomposeFin'Symm,
      Units.val_mul,Units.val_pow_eq_pow_val,Units.val_neg,Units.val_one,mul_ite,mul_zero]
  · rw [ite_eq_right hc]
    refine sum_eq_zero fun τ _ => ite_eq_right ?_
    exact fun hp => hc ((h x τ).mp hp).1

theorem weightTerm_single (μ v : Shape (d+1)) :
    weightTerm μ v =
      ∑ x : Fin (d+2), if v 0 = μ 0 + x.val then
        (-1 : ℤ)^x.val * numerator (singleShape x)
          (fun i => shifted (tail μ) i - (v i.succ : ℤ)) else 0 := by
  unfold weightTerm
  refine one_group (fun σ => ∀ i, (v i : ℤ) = shifted μ i + (σ i).val)
    (fun x => v 0 = μ 0 + x.val) (fun i => shifted (tail μ) i - (v i.succ : ℤ)) ?_
  intro x τ
  rw [Fin.forall_fin_succ,decomposeFin'Symm_zero,funext_iff]
  refine and_congr ?_ (forall_congr' fun i => ?_)
  · simp only [shifted,Fin.val_zero]
    omega
  · rw [Function.comp_apply,singleShape_shift,decomposeFin'Symm_succ]
    simp only [shifted,tail,Fin.val_succ]
    omega

theorem chargeSum_single (n : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2))) :
    chargeSum n l s =
      if s.sum 0 + n + 1 = l 1 + s.card then
        ∑ x : Fin (d+2), (-1 : ℤ)^x.val * numerator (singleShape x)
          (fun i => shifted (tail (tail l)) i - (s.sum i.succ : ℤ)) else 0 := by
  unfold chargeSum
  rw [ite_sum_zero]
  refine one_group (Charged n l s) (fun _ => s.sum 0 + n + 1 = l 1 + s.card)
    (fun i => shifted (tail (tail l)) i - (s.sum i.succ : ℤ)) ?_
  intro x τ
  unfold Charged
  rw [funext_iff]
  refine and_congr_right fun _ => forall_congr' fun i => ?_
  rw [Function.comp_apply,singleShape_shift,decomposeFin'Symm_succ]
  simp only [shifted,tail,Fin.val_succ]
  omega

end
end FixedRank.Errors
