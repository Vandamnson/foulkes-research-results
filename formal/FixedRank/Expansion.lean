import FixedRank.Symmetry
import FixedRank.Weights

/-! Existence of a finite Schur expansion for the multiset character. -/
namespace FixedRank
noncomputable section
open Finset
variable {d a b : ℕ}

theorem shifted_of_strictAnti {d : ℕ} {p : Exponent d} (hp : StrictAnti p)
    (hlast : -(d : ℤ) ≤ p (Fin.last d)) :
    ∃ l : Shape d, Antitone l ∧ shifted l = p := by
  have key : ∀ n : ℕ, ∀ i j : Fin (d+1), j.val = i.val + n →
      p j + (j.val : ℤ) ≤ p i + (i.val : ℤ) := by
    intro n
    induction n with
    | zero =>
      intro i j h
      have : j = i := Fin.ext (by omega)
      subst this
      exact le_refl _
    | succ n ih =>
      intro i j h
      have hkl : i.val + n < d + 1 := by have := j.isLt; omega
      have h1 : p ⟨i.val + n, hkl⟩ + ((i.val + n : ℕ) : ℤ) ≤ p i + (i.val : ℤ) :=
        ih i ⟨i.val + n, hkl⟩ rfl
      have h2 : p j < p ⟨i.val + n, hkl⟩ :=
        hp (Fin.lt_def.mpr (show i.val + n < j.val by omega))
      push_cast at h1
      omega
  have hnn : ∀ i : Fin (d+1), 0 ≤ p i + (i.val : ℤ) := by
    intro i
    have hi := i.isLt
    have := key (d - i.val) i (Fin.last d) (by rw [Fin.val_last]; omega)
    rw [Fin.val_last] at this
    omega
  refine ⟨fun i => (p i + (i.val : ℤ)).toNat, ?_, ?_⟩
  · intro i j hij
    exact Int.toNat_le_toNat
      (key (j.val - i.val) i j (by have := Fin.le_def.mp hij; omega))
  · funext i
    show (((p i + (i.val : ℤ)).toNat : ℕ) : ℤ) - (i.val : ℤ) = p i
    rw [Int.toNat_of_nonneg (hnn i)]
    omega

theorem dominant_support {p : Exponent d} (hp : StrictAnti p) (h : cleared a b p ≠ 0) :
    ∃ l, IsShape a b l ∧ shifted l = p := by
  unfold cleared at h
  obtain ⟨σ,_,hs⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have hw : weightCount a b (fun i => p i + (σ i).val) ≠ 0 := by
    intro he
    rw [he, Nat.cast_zero, mul_zero] at hs
    exact hs rfl

  obtain ⟨s,hcard,hsum,hp'⟩ := (weight_positive_iff _ _ _).mp (Nat.pos_of_ne_zero hw)
  have hlast : -(d : ℤ) ≤ p (Fin.last d) := by
    have he := hp' (Fin.last d)
    have hv := (σ (Fin.last d)).isLt
    omega
  obtain ⟨l,hanti,rfl⟩ := shifted_of_strictAnti hp hlast
  refine ⟨l,⟨hanti,?_⟩,rfl⟩
  have hShift : ∀ i, s.sum i + i.val = l i + (σ i).val := by
    intro i
    have hi := hp' i
    dsimp only [shifted] at hi
    omega
  have he := Finset.sum_congr (s₁:=Finset.univ) rfl (fun i _ => hShift i)
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib,
    Equiv.sum_comp σ (fun i : Fin (d+1) => i.val)] at he
  have ht := total_mass hsum
  rw [hcard] at ht
  unfold mass at ht
  omega

theorem shape_finset (a b d : ℕ) : ∃ S : Finset (Shape d), ∀ l, l ∈ S ↔ IsShape a b l := by
  classical
  let B := Finset.univ.image (fun v : Fin (d+1) → Fin (a*b+1) => (fun i => (v i).val : Shape d))
  refine ⟨B.filter (IsShape a b), fun l => ?_⟩
  rw [Finset.mem_filter]
  refine ⟨And.right, fun hl => ⟨?_,hl⟩⟩
  exact Finset.mem_image.mpr ⟨fun i => ⟨l i, Nat.lt_succ_of_le
    ((slot_le_mass l i).trans_eq hl.2)⟩, Finset.mem_univ _,rfl⟩

theorem schur_exists (a b d : ℕ) :
    ∃ (S : Finset (Shape d)) (c : Shape d → ℤ), SchurExpansion a b S c := by
  classical
  obtain ⟨S,hS⟩ := shape_finset a b d
  let c := fun l : Shape d => if l ∈ S then coeff a b l else 0
  refine ⟨S,c,fun m h => (hS m).mp h,fun m h => by simp [c,h],?_⟩
  let g := fun p => ∑ m ∈ S, c m * numerator m p
  have hg : Alternating g := by
    intro p τ
    unfold g
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun m _ => by rw [numerator_alternating m p τ, mul_assoc]
  suffices h : cleared a b = g from congrFun h
  apply Alternating.ext (cleared_alternating a b) hg
  intro p hp
  unfold g
  by_cases hex : ∃ l, IsShape a b l ∧ shifted l = p
  · obtain ⟨l,hl,rfl⟩ := hex
    have hmem := (hS l).mpr hl
    rw [cleared_dominant, ← coeff_eq_alternant hl, Finset.sum_eq_single l]
    · simp [c, hmem, numerator_dominant hl.1 hl.1]
    · intro m hm hne
      simp [numerator_dominant hl.1 ((hS m).mp hm).1, Ne.symm hne]
    · exact fun hn => (hn hmem).elim
  · have hz : cleared a b p = 0 := by
      by_contra hn
      exact hex (dominant_support hp hn)
    rw [hz]
    symm
    apply Finset.sum_eq_zero
    intro m hm
    have hshape := (hS m).mp hm
    suffices h : numerator m p = 0 by rw [h,mul_zero]
    apply Finset.sum_eq_zero
    intro σ _
    by_cases he : p = shifted m ∘ σ
    swap
    · simp [he]
    exfalso
    have hmono : StrictMono σ := by
      intro i j hij
      have hlt := hp hij
      rw [he] at hlt
      exact (shifted_strict hshape.1).lt_iff_gt.mp hlt
    have hs : σ = 1 := Equiv.ext fun _ => hmono.apply_eq
    subst σ
    exact hex ⟨m,hshape,he.symm⟩

end
end FixedRank
