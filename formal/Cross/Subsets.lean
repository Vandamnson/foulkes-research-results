import Cross.Vertical

/-! Lowering a subset of coordinates preserves alternation after summing
over all subsets. It also preserves the lower support bound. -/
namespace FixedRank.Cross
open Finset
variable {d : ℕ}

def dec (p : Exponent d) (s : Finset (Fin (d+1))) : Exponent d :=
  fun i => p i - (if i ∈ s then 1 else 0)

def strip (F : ℕ → Exponent d → ℤ) (p : Exponent d) : ℤ :=
  ∑ s : Finset (Fin (d+1)), (-1:ℤ)^s.card * F s.card (dec p s)

theorem strip_alt {F : ℕ → Exponent d → ℤ} (ha : ∀ k, Alternating (F k)) :
    Alternating (strip F) := by
  intro p τ
  unfold strip
  rw [sum_mul]
  apply Fintype.sum_equiv (Equiv.finsetCongr τ)
  intro s
  have he : dec (p ∘ τ) s = dec p (s.map τ.toEmbedding) ∘ τ := by
    funext i
    simp only [dec, Function.comp_apply, mem_map_equiv, Equiv.symm_apply_apply]
  rw [Equiv.finsetCongr_apply, card_map, he, ha s.card _ τ, mul_assoc]

theorem strip_bound {F : ℕ → Exponent d → ℤ}
    (hb : ∀ k p, F k p ≠ 0 → ∀ i, -(d:ℤ) ≤ p i) :
    ∀ p, strip F p ≠ 0 → ∀ i, -(d:ℤ) ≤ p i := by
  intro p hp i
  unfold strip at hp
  obtain ⟨s, _, hs⟩ := exists_ne_zero_of_sum_ne_zero hp
  have hf : F s.card (dec p s) ≠ 0 := by
    intro hz
    rw [hz, mul_zero] at hs
    exact hs rfl
  have hi := hb _ _ hf i
  unfold dec at hi
  split at hi <;> omega

end FixedRank.Cross
