import FixedRank.Schur
import Mathlib.Algebra.Group.Units.Equiv
import Mathlib.Data.Fin.Tuple.Sort

namespace FixedRank
open Finset
variable {d : ℕ}

def Alternating (f : Exponent d → ℤ) : Prop :=
  ∀ (p : Exponent d) (τ : Equiv.Perm (Fin (d+1))),
    f (p ∘ τ) = f p * (Equiv.Perm.sign τ : ℤ)

private theorem perm_sum (s : Multiset (Shape d)) (τ : Equiv.Perm (Fin (d+1))) :
    (s.map (fun v => v ∘ τ)).sum = s.sum ∘ τ := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [Multiset.map_cons, Multiset.sum_cons, ih, Multiset.sum_cons]
    rfl

private theorem perm_weight {a b : ℕ} {p : Exponent d} {s : Multiset (Shape d)}
    (h : s.card = a ∧ (∀ v ∈ s, mass v = b) ∧ ∀ i, (s.sum i : ℤ) = p i)
    (τ : Equiv.Perm (Fin (d+1))) :
    let t := s.map (fun v => v ∘ τ)
    t.card = a ∧ (∀ v ∈ t, mass v = b) ∧ ∀ i, (t.sum i : ℤ) = (p ∘ τ) i := by
  dsimp only
  refine ⟨(Multiset.card_map _ _).trans h.1, ?_, ?_⟩
  · intro v hv
    obtain ⟨w,hw,rfl⟩ := Multiset.mem_map.mp hv
    exact (Equiv.sum_comp τ w).trans (h.2.1 w hw)
  · intro i
    rw [perm_sum]
    exact h.2.2 (τ i)

theorem weightCount_perm (a b : ℕ) (p : Exponent d) (τ : Equiv.Perm (Fin (d+1))) :
    weightCount a b (p ∘ τ) = weightCount a b p := by
  unfold weightCount
  symm
  apply Nat.card_congr
  exact {
    toFun := fun x => ⟨_, perm_weight x.property τ⟩
    invFun := fun x => ⟨_, by
      simpa only [Function.comp_assoc, Equiv.self_comp_symm, Function.comp_id] using
        perm_weight x.property τ.symm⟩
    left_inv := by
      intro x
      apply Subtype.ext
      change ((x.val.map fun v => v ∘ τ).map fun v => v ∘ τ.symm) = x.val
      simp [Multiset.map_map, Function.comp_def]
    right_inv := by
      intro x
      apply Subtype.ext
      change ((x.val.map fun v => v ∘ τ.symm).map fun v => v ∘ τ) = x.val
      simp [Multiset.map_map, Function.comp_def] }

theorem cleared_alternating (a b : ℕ) : Alternating (d := d) (cleared a b) := by
  intro p τ
  unfold cleared
  rw [Finset.sum_mul]
  symm
  apply Fintype.sum_equiv (Equiv.mulRight τ)
  intro σ
  change _ = (Equiv.Perm.sign (σ * τ) : ℤ) *
    (weightCount a b ((fun i => p i + (σ i).val) ∘ τ) : ℤ)
  rw [weightCount_perm, Equiv.Perm.sign_mul, Units.val_mul, mul_right_comm]

theorem numerator_alternating (m : Shape d) : Alternating (numerator m) := by
  intro p τ
  unfold numerator
  rw [Finset.sum_mul]
  symm
  apply Fintype.sum_equiv (Equiv.mulRight τ)
  intro σ
  have he : p ∘ τ = shifted m ∘ (Equiv.mulRight τ) σ ↔ p = shifted m ∘ σ := by
    change p ∘ τ = (shifted m ∘ σ) ∘ τ ↔ _
    constructor
    · intro h
      exact τ.surjective.injective_comp_right h
    · intro h
      rw [h]
  simp only [he]
  by_cases h : p = shifted m ∘ σ <;> simp [h]

theorem Alternating.off_regular {f : Exponent d → ℤ} (hf : Alternating f)
    {p : Exponent d} (hp : ¬ Function.Injective p) : f p = 0 := by
  obtain ⟨i,j,hij,hne⟩ : ∃ i j, p i = p j ∧ i ≠ j := by
    by_contra hn
    exact hp fun i j h => Classical.byContradiction fun ne => hn ⟨i,j,h,ne⟩
  have he : p ∘ Equiv.swap i j = p := by
    funext k
    by_cases hi : k = i
    · simp [hi,hij]
    by_cases hj : k = j
    · simp [hj,hij]
    simp [Equiv.swap_apply_of_ne_of_ne hi hj]
  have h := hf p (Equiv.swap i j)
  rw [he, Equiv.Perm.sign_swap hne] at h
  simp at h
  omega

theorem Alternating.ext {f g : Exponent d → ℤ} (hf : Alternating f) (hg : Alternating g)
    (h : ∀ p : Exponent d, StrictAnti p → f p = g p) : f = g := by
  funext p
  by_cases hp : Function.Injective p
  · let τ := Tuple.sort (fun i => OrderDual.toDual (p i))
    have hm : Antitone (p ∘ τ) := Tuple.monotone_sort (fun i => OrderDual.toDual (p i))
    have ha := hm.strictAnti_of_injective (hp.comp τ.injective)
    have he := h _ ha
    have h₁ := hf (p ∘ τ) τ.symm
    have h₂ := hg (p ∘ τ) τ.symm
    rw [he] at h₁
    simpa only [Function.comp_assoc, Equiv.self_comp_symm, Function.comp_id] using
      h₁.trans h₂.symm
  · rw [hf.off_regular hp, hg.off_regular hp]

end FixedRank
