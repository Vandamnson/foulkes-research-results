import Series.Convolution
import Series.PieriRule
import Series.Branch

/-! Schur nonnegativity is preserved when adjoining any finite
list of complete symmetric factors. -/
namespace FixedRank.Allocation
open Series
noncomputable section

variable {d : ℕ} {F : Exponent d → ℤ}

def Good (F : Exponent d → ℤ) : Prop :=
  Symmetric F ∧ (∃ n, Homogeneous n F) ∧ ∀ l, Antitone l → 0 ≤ clear F (shifted l)

theorem good_timesH (j : ℕ) (h : Good F) : Good (timesH j F) := by
  obtain ⟨hs,⟨n,hn⟩,hp⟩ := h
  refine ⟨symmetric_timesH j hs,⟨n+j,homogeneous_timesH j hn⟩,?_⟩
  intro l hl
  rw [clear_timesH]
  exact timesH_nonneg j l hl F hs hn hp

def applyStrips (L : List ℕ) (F : Exponent d → ℤ) : Exponent d → ℤ :=
  L.foldr timesH F

@[simp] theorem applyStrips_nil (F : Exponent d → ℤ) : applyStrips [] F = F := rfl

theorem applyStrips_cons (j : ℕ) (L : List ℕ) (F : Exponent d → ℤ) :
    applyStrips (j :: L) F = timesH j (applyStrips L F) := rfl

theorem good_strips (L : List ℕ) (h : Good F) : Good (applyStrips L F) := by
  induction L with
  | nil => exact h
  | cons j L ih => exact good_timesH j ih

theorem clear_applyStrips (L : List ℕ) (F : Exponent d → ℤ) :
    clear (applyStrips L F) = applyStrips L (clear F) := by
  induction L with
  | nil => rfl
  | cons j L ih => rw [applyStrips_cons,clear_timesH,ih,applyStrips_cons]

end
end FixedRank.Allocation
