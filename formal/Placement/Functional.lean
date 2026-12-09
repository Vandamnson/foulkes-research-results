import Errors.Slack
import Errors.Control
import Layers.OversizeSplit
import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! Evaluation of a cleared character on a finite family of placements.
Each horizontal strip adds an independent monomial to the family. -/
namespace FixedRank.Placement
open Errors Layers Finset
noncomputable section

variable {d : ℕ} {β : Type*}

def evalWeight (t v : Shape d) : (Exponent d → ℤ) →+ ℤ where
  toFun F := F (unfilled t v)
  map_zero' := rfl
  map_add' _ _ := rfl

theorem evalWeight_apply (t v : Shape d) (F : Exponent d → ℤ) :
    evalWeight t v F = F (unfilled t v) := rfl

def evalFamily (t : Shape d) (S : Finset β) (wt : β → Shape d) :
    (Exponent d → ℤ) →+ ℤ :=
  ∑ b ∈ S, evalWeight t (wt b)

theorem evalFamily_apply (t : Shape d) (S : Finset β) (wt : β → Shape d)
    (F : Exponent d → ℤ) :
    evalFamily t S wt F = ∑ b ∈ S, F (unfilled t (wt b)) := by
  simp only [evalFamily, AddMonoidHom.finsetSum_apply, evalWeight_apply]

theorem evalWeight_empty (t v : Shape d) :
    evalWeight t v (numerator (0 : Shape d)) = weightTerm t v := by
  rw [evalWeight_apply, numerator, weightTerm]
  refine sum_congr rfl fun σ _ => ?_
  have he : unfilled t v = shifted (0 : Shape d) ∘ σ ↔
      ∀ i, (v i : ℤ) = shifted t i + (σ i).val := by
    rw [funext_iff]
    apply forall_congr'
    intro i
    simp only [unfilled, Function.comp_apply, shifted, Pi.zero_apply, Nat.cast_zero]
    omega
  simp only [he]

theorem evalFamily_empty (t : Shape d) (S : Finset β) (wt : β → Shape d) :
    evalFamily t S wt (numerator (0 : Shape d)) = ∑ b ∈ S, weightTerm t (wt b) := by
  rw [evalFamily, AddMonoidHom.finsetSum_apply]
  exact sum_congr rfl fun b _ => evalWeight_empty t (wt b)

theorem evalFamily_strips_nil (t : Shape d) (S : Finset β) (wt : β → Shape d) :
    evalFamily t S wt (strips d []) = ∑ b ∈ S, weightTerm t (wt b) :=
  evalFamily_empty t S wt

theorem unfilled_add (t v w : Shape d) :
    unfilled t (v+w) = fun i => unfilled t v i - (w i : ℤ) := by
  funext i
  simp only [unfilled, Pi.add_apply, Nat.cast_add]
  omega

theorem evalFamily_timesH (t : Shape d) (S : Finset β) (wt : β → Shape d)
    (j : ℕ) (F : Exponent d → ℤ) :
    evalFamily t S wt (timesH j F) =
      evalFamily t (S ×ˢ monomials d j) (fun z => wt z.1 + z.2) F := by
  rw [evalFamily_apply, evalFamily_apply, sum_product]
  refine sum_congr rfl fun b _ => ?_
  unfold timesH
  refine sum_congr rfl fun w _ => ?_
  exact congrArg F (unfilled_add t (wt b) w).symm

theorem evalFamily_strips_cons (t : Shape d) (S : Finset β) (wt : β → Shape d)
    (j : ℕ) (L : List ℕ) :
    evalFamily t S wt (strips d (j :: L)) =
      evalFamily t (S ×ˢ monomials d j) (fun z => wt z.1 + z.2) (strips d L) :=
  evalFamily_timesH t S wt j (strips d L)

end
end FixedRank.Placement
