import Series.Adjoin
import Series.Slice

/-! Transfer of split characters through sigma fibers: `clear` is additive over finite
sums, and `counts` along an equivalence with a sigma type splits as a sum of fiber counts. -/
namespace FixedRank.Square
open FixedRank.Series Finset
noncomputable section

theorem clear_sum {ι : Type} [Fintype ι] {d : ℕ} (F : ι → Exponent d → ℤ)
    (p : Exponent d) :
    clear (fun q => ∑ i, F i q) p = ∑ i, clear (F i) p := by
  simp only [clear, Finset.mul_sum]
  exact Finset.sum_comm

theorem counts_sigma_equiv {ι α : Type} [Fintype ι] {β : ι → Type} [∀ i, Finite (β i)]
    {d : ℕ} (wt : α → Shape d) (w : ∀ i, β i → Shape d) (e : α ≃ Σ i, β i)
    (he : ∀ x, wt x = w (e x).1 (e x).2) :
    counts wt = fun p => ∑ i, counts (w i) p := by
  funext p
  simp only [counts]
  have h₁ : {x : α // ∀ j, (wt x j : ℤ) = p j} ≃
      {s : Σ i, β i // ∀ j, (w s.1 s.2 j : ℤ) = p j} :=
    e.subtypeEquiv (fun x => by rw [he x])
  have h₂ : {s : Σ i, β i // ∀ j, (w s.1 s.2 j : ℤ) = p j} ≃
      Σ i, {y : β i // ∀ j, (w i y j : ℤ) = p j} :=
    { toFun := fun s => ⟨s.1.1, ⟨s.1.2, s.2⟩⟩
      invFun := fun t => ⟨⟨t.1, t.2.1⟩, t.2.2⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  rw [Nat.card_congr (h₁.trans h₂), Nat.card_sigma, Nat.cast_sum]

end

end FixedRank.Square

