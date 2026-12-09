import FixedRank.Horizontal

/-! Finite expansion for any homogeneous symmetric system of integer
weight multiplicities. Positivity is an independent question. -/
namespace FixedRank.Series
open Finset
noncomputable section
variable {d n : ℕ}

def clear (F : Exponent d → ℤ) (p : Exponent d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)), (Equiv.Perm.sign σ : ℤ) *
    F (fun i => p i + (σ i).val)

def Symmetric (F : Exponent d → ℤ) : Prop :=
  ∀ (p : Exponent d) (τ : Equiv.Perm (Fin (d+1))), F (p ∘ τ) = F p

def Homogeneous (n : ℕ) (F : Exponent d → ℤ) : Prop :=
  ∀ p, F p ≠ 0 → (∀ i, 0 ≤ p i) ∧ ∑ i, p i = (n : ℤ)

theorem alt_clear {F : Exponent d → ℤ} (hf : Symmetric F) : Alternating (clear F) := by
  intro p τ
  unfold clear
  rw [Finset.sum_mul]
  symm
  apply Fintype.sum_equiv (Equiv.mulRight τ)
  intro σ
  change _ = (Equiv.Perm.sign (σ * τ) : ℤ) *
    F ((fun i => p i + (σ i).val) ∘ τ)
  rw [hf, Equiv.Perm.sign_mul, Units.val_mul, mul_right_comm]

theorem shape_support {F : Exponent d → ℤ} (hf : Homogeneous n F)
    {p : Exponent d} (hp : StrictAnti p) (h : clear F p ≠ 0) :
    ∃ l, IsShape n 1 l ∧ shifted l = p := by
  unfold clear at h
  obtain ⟨σ,_,hs⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  obtain ⟨hn,ht⟩ := hf _ (right_ne_zero_of_mul hs)
  have hlast : -(d : ℤ) ≤ p (Fin.last d) := by
    have he := hn (Fin.last d)
    have hv := (σ (Fin.last d)).isLt
    omega
  obtain ⟨l,hanti,rfl⟩ := shifted_of_strictAnti hp hlast
  refine ⟨l,⟨hanti,?_⟩,rfl⟩
  rw [sum_add_distrib,shift_sum,Equiv.sum_comp σ (fun i : Fin (d+1) => (i.val : ℤ))] at ht
  change mass l = n * 1
  omega

theorem expansion {F : Exponent d → ℤ} (hs : Symmetric F) (hn : Homogeneous n F) :
    ∃ S : Finset (Shape d), (∀ m, m ∈ S ↔ IsShape n 1 m) ∧
      ∀ p, clear F p = ∑ m ∈ S, clear F (shifted m) * numerator m p := by
  classical
  obtain ⟨S,hS⟩ := shape_finset n 1 d
  refine ⟨S,hS,?_⟩
  let g := fun p => ∑ m ∈ S, clear F (shifted m) * numerator m p
  have hg : Alternating g := by
    intro p τ
    unfold g
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun m _ => by rw [numerator_alternating m p τ, mul_assoc]
  suffices h : clear F = g from congrFun h
  apply Alternating.ext (alt_clear hs) hg
  intro p hp
  unfold g
  by_cases hex : ∃ l, IsShape n 1 l ∧ shifted l = p
  · obtain ⟨l,hl,rfl⟩ := hex
    rw [Finset.sum_eq_single l]
    · simp [numerator_dominant hl.1 hl.1]
    · intro m hm hne
      simp [numerator_dominant hl.1 ((hS m).mp hm).1, Ne.symm hne]
    · exact fun he => (he ((hS l).mpr hl)).elim
  · have hz : clear F p = 0 := by
      by_contra h
      exact hex (shape_support hn hp h)
    rw [hz]
    symm
    apply Finset.sum_eq_zero
    intro m hm
    have hshape := (hS m).mp hm
    suffices h : numerator m p = 0 by rw [h,mul_zero]
    apply Finset.sum_eq_zero
    intro σ _
    split
    next he =>
      exfalso
      have hmono : StrictMono σ := by
        intro i j hij
        have hlt := hp hij
        rw [he] at hlt
        exact (shifted_strict hshape.1).lt_iff_gt.mp hlt
      have heq : σ = 1 := Equiv.ext fun _ => hmono.apply_eq
      subst σ
      exact hex ⟨m,hshape,he.symm⟩
    next => rfl

end
end FixedRank.Series
