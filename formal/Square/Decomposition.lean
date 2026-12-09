import Square.Base
import Square.BranchUnique
import Square.SliceBranch
import Square.Restrict
import Square.Pieri
import Square.Slack

/-! The character of multisets of quadratic monomials is the
multiplicity-free sum of Schur characters indexed by even shapes.
Specialize the first variable to one. In the lower rank, Pieri counts
even inner shapes. Reflection identifies these with even outer shapes,
and triangular uniqueness recovers the original coefficients. -/
namespace FixedRank.Square
open Finset Series
variable {d : ℕ}

private theorem branch_card (k : ℕ) (S : Finset (Shape (d+1)))
    (hS : ∀ m, m ∈ S ↔ IsShape (k*2) 1 m) (t : Shape d) :
    (Nat.card {m : Shape (d+1) // Antitone m ∧ mass m = 2*k ∧
      AllEven m ∧ Branches m t} : ℤ) =
    ∑ m ∈ S, if Branches m t then (if AllEven m then (1 : ℤ) else 0) else 0 := by
  let R := S.filter fun m => AllEven m ∧ Branches m t
  have hR (m : Shape (d+1)) : m ∈ R ↔ Antitone m ∧ mass m = 2*k ∧
      AllEven m ∧ Branches m t := by
    unfold R
    rw [mem_filter,hS]
    change ((Antitone m ∧ mass m = k*2*1) ∧ _) ↔ _
    rw [Nat.mul_one,Nat.mul_comm k 2,and_assoc]
  let e : {m : Shape (d+1) // Antitone m ∧ mass m = 2*k ∧ AllEven m ∧ Branches m t} ≃ ↥R :=
    Equiv.subtypeEquivRight fun m => (hR m).symm
  rw [Nat.card_congr e,Nat.card_eq_fintype_card,Fintype.card_coe]
  unfold R
  rw [← Finset.sum_boole]
  refine sum_congr rfl fun m _ => ?_
  by_cases h : Branches m t <;> simp [h]

private theorem step_sum (k : ℕ) (t : Shape d) (ht : Antitone t)
    (ih : ∀ l (m : Shape d), IsShape l 2 m → coeff l 2 m = if AllEven m then 1 else 0) :
    clear (slice (k*2) (weights k 2)) (shifted t) =
      (Nat.card {m : Shape (d+1) // Antitone m ∧ mass m = 2*k ∧
        AllEven m ∧ Branches m t} : ℤ) := by
  rw [slice_cleared, Nat.card_congr ((reflectEquiv t k).trans (slackEquiv t k).symm),
    Nat.card_sigma, Nat.cast_sum]
  refine sum_congr rfl fun z _ => ?_
  exact pieri_count _ _ t ht (ih _)

theorem square_coeff (k : ℕ) (m : Shape d) (hm : IsShape k 2 m) :
    coeff k 2 m = if AllEven m then 1 else 0 := by
  induction d generalizing k with
  | zero =>
    have h : AllEven m := by
      intro i
      have he := hm.2
      rw [Fin.sum_univ_succ] at he
      simp at he
      rw [show i = 0 from Fin.ext (by change i.val = 0; omega),he]
      exact ⟨k,by omega⟩
    rw [ite_eq_left h,rank_one_coeff]
  | succ d ih =>
    have hslice := slice_branch (weights_symmetric k 2 (d+1)) (weights_homogeneous k 2 (d+1))
    obtain ⟨S,hS,_⟩ := hslice 0 (fun _ _ _ => le_rfl)
    have hdeg (v) (hv : v ∈ S) : Antitone v ∧ mass v = k*2 :=
      ⟨((hS v).mp hv).1,((hS v).mp hv).2.trans (mul_one _)⟩
    have hmem : m ∈ S := (hS m).mpr ⟨hm.1,hm.2.trans (mul_one _).symm⟩
    rw [coeff_eq_alternant hm,← cleared_dominant]
    refine branch_unique S (k*2) hdeg (fun v => clear (weights k 2) (shifted v))
      (fun v => if AllEven v then 1 else 0) ?_ m hmem
    intro t ht
    obtain ⟨U,hU,hu⟩ := hslice t ht
    have heq : U = S := Finset.ext fun v => (hU v).trans (hS v).symm
    subst U
    rw [← hu,step_sum k t ht ih,branch_card k S hS]

end FixedRank.Square
