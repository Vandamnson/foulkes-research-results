import Series.Convolution
import Series.Refine

/-! Exact coefficient operations for adjoining a single symmetric power.
The labels already include multiplicity, so convolution is literal counting. -/
namespace FixedRank.Series
open Finset Radial.Words
noncomputable section
variable {d : ℕ} {β : Type*}

def counts (wt : β → Shape d) (p : Exponent d) : ℤ :=
  Nat.card {y // ∀ i, (wt y i : ℤ) = p i}

abbrev Letter (d j : ℕ) := {v : Shape d // v ∈ monomials d j}

def plusLetter (j : ℕ) (wt : β → Shape d) (y : Letter d j × β) : Shape d :=
  y.1.val + wt y.2

theorem letter_counts [Finite β] (j : ℕ) (wt : β → Shape d) :
    counts (plusLetter j wt) = timesH j (counts wt) := by
  classical
  funext p
  let A := {z : Letter d j × β // ∀ i, (plusLetter j wt z i : ℤ) = p i}
  let B (v : Letter d j) := {y : β // ∀ i, (wt y i : ℤ) = p i - (v.val i : ℤ)}
  let e : A ≃ Σ v, B v := {
    toFun := fun z => ⟨z.val.1,z.val.2,fun i => by
      have h := z.property i
      simp only [plusLetter,Pi.add_apply,Nat.cast_add] at h
      omega⟩
    invFun := fun z => ⟨(z.1,z.2.val),fun i => by
      have h := z.2.property i
      simp only [plusLetter,Pi.add_apply,Nat.cast_add]
      omega⟩
    left_inv := fun _ => rfl
    right_inv := fun _ => rfl }
  change (Nat.card A : ℤ) = ∑ v ∈ monomials d j, counts wt (fun i => p i - v i)
  rw [Nat.card_congr e,Nat.card_sigma,Nat.cast_sum,← Finset.sum_attach (monomials d j)]
  rfl

theorem letter_clear [Finite β] (j : ℕ) (wt : β → Shape d) (l : Shape d) :
    fiberSchur (plusLetter j wt) l = timesH j (clear (counts wt)) (shifted l) := by
  change clear (counts (plusLetter j wt)) (shifted l) = _
  rw [letter_counts,clear_timesH]

end
end FixedRank.Series
