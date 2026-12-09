import FixedRank.GapBounds
import Mathlib.Data.Fintype.Sum

/-! One rounding constant for linear equalities and inequalities.
The matrix is fixed independently of every right hand side. -/
namespace FixedRank

variable {ι κ G : Type*} [Fintype ι] [Fintype κ] [AddCommGroup G]

theorem constrained_contraction (A : (ι → ℤ) →+ G) (B : (ι → ℤ) →+ (κ → ℤ)) :
    ∃ C : ℕ, ∀ (b : κ → ℤ) (w₀ w : ι → ℤ), A w = A w₀ → b ≤ B w₀ → b ≤ B w →
      ∀ q : ℕ, 0 < q → ∃ y : ι → ℤ, A y = A w₀ ∧ b ≤ B y ∧ Rounded q C w₀ w y ∧
        (∀ i, min (w₀ i) (w i) ≤ y i ∧ y i ≤ max (w₀ i) (w i)) ∧
        ∀ j, min (B w₀ j) (B w j) ≤ B y j ∧ B y j ≤ max (B w₀ j) (B w j) := by
  -- restriction maps from the combined (variable ⊕ slack) coordinates
  let L : ((ι ⊕ κ) → ℤ) →+ (ι → ℤ) :=
    { toFun := fun z => z ∘ Sum.inl, map_zero' := rfl, map_add' := fun _ _ => rfl }
  let R : ((ι ⊕ κ) → ℤ) →+ (κ → ℤ) :=
    { toFun := fun z => z ∘ Sum.inr, map_zero' := rfl, map_add' := fun _ _ => rfl }
  -- the fixed equality map z ↦ (A x, B x - s) for z = Sum.elim x s
  let M : ((ι ⊕ κ) → ℤ) →+ G × (κ → ℤ) := (A.comp L).prod (B.comp L - R)
  have hM : ∀ z : (ι ⊕ κ) → ℤ,
      M z = (A (z ∘ Sum.inl), B (z ∘ Sum.inl) - z ∘ Sum.inr) := fun _ => rfl
  obtain ⟨C, hC⟩ := integer_fiber_contraction M
  refine ⟨C, ?_⟩
  intro b w₀ w hA hb₀ hb q hq
  -- both lifted points lie in the same fiber of M
  have hfib : M (Sum.elim w (B w - b)) = M (Sum.elim w₀ (B w₀ - b)) := by
    simp only [hM, Sum.elim_comp_inl, Sum.elim_comp_inr, hA, sub_sub_cancel]
  obtain ⟨z', hz'M, hz'⟩ :=
    hC (Sum.elim w₀ (B w₀ - b)) (Sum.elim w (B w - b)) hfib q hq
  simp only [hM, Sum.elim_comp_inl, Sum.elim_comp_inr, sub_sub_cancel,
    Prod.mk.injEq] at hz'M
  obtain ⟨hAy, hBy⟩ := hz'M
  have hBy' : ∀ j, B (z' ∘ Sum.inl) j = b j + z' (Sum.inr j) := by
    intro j
    have h := congrFun hBy j
    simp only [Pi.sub_apply, Function.comp_apply] at h
    omega
  refine ⟨z' ∘ Sum.inl, hAy, ?_, ?_, ?_, ?_⟩
  · -- b ≤ B y, since the slack coordinate of z' stays between two nonnegative values
    intro j
    have h1 := hz' (Sum.inr j)
    simp only [Sum.elim_inr, Pi.sub_apply] at h1
    obtain ⟨h1, -, -⟩ := h1
    have hz : 0 ≤ z' (Sum.inr j) :=
      le_trans (le_min (sub_nonneg.mpr (hb₀ j)) (sub_nonneg.mpr (hb j))) h1
    rw [hBy' j]
    exact le_add_of_nonneg_right hz
  · -- rounding estimate on the variable coordinates
    intro i
    exact (hz' (Sum.inl i)).2.2
  · -- box condition on the variable coordinates
    intro i
    exact ⟨(hz' (Sum.inl i)).1, (hz' (Sum.inl i)).2.1⟩
  · -- box condition on B y, transported from the slack coordinates
    intro j
    have h1 := hz' (Sum.inr j)
    simp only [Sum.elim_inr, Pi.sub_apply] at h1
    obtain ⟨h1, h2, -⟩ := h1
    rw [hBy' j]
    constructor <;> omega

end FixedRank
