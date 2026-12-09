import Series.Fibers

/-! A word at which a weight vector is nonzero realizes the specified
letter counts. In particular, every noncolumn highest weight forces
a repeated letter in each word of its support. -/

namespace FixedRank.Radial.Words
open Finset

variable {α : Type} [Fintype α] [DecidableEq α] {d : ℕ}

theorem word_weight_count (p : Exponent d) (f : (action α d).weight p)
    (w : Word α d) (hw : f.val w ≠ 0) (k : Ix d) :
    ((univ.filter fun s => w s = k).card : ℤ) = p k := by
  let wt : Word α d → Shape d := fun v i => ∑ s, if v s = i then 1 else 0
  have hv := congrFun (((action α d).mem_weight.mp f.property) k) w
  change E k k f.val w = (p k : ℂ) * f.val w at hv
  rw [E_fiber_diag id wt (fun _ _ => rfl)] at hv
  have he : (wt w k : ℤ) = p k := by
    exact_mod_cast mul_right_cancel₀ hw hv
  simpa [wt] using he

theorem repeated_letter (p : Exponent d) (k : Ix d) (hk : 2 ≤ p k)
    (f : (action α d).weight p) (w : Word α d) (hw : f.val w ≠ 0) :
    ∃ i j, i ≠ j ∧ w i = w j := by
  have hc : 1 < (univ.filter fun s => w s = k).card := by
    have he := word_weight_count p f w hw k
    omega
  obtain ⟨i, hi, j, hj, hne⟩ := Finset.one_lt_card.mp hc
  exact ⟨i, j, hne, (mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm⟩

theorem two_le_first_of_noncolumn (l : Shape d) (hl : Antitone l)
    (hn : ¬ ∀ i, l i ≤ 1) : 2 ≤ l 0 := by
  by_contra h
  apply hn
  intro i
  exact (hl (Fin.zero_le i)).trans (by omega)

end FixedRank.Radial.Words
