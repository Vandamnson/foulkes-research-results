import FixedRank.Pieri
import FixedRank.TailAlt

/-! The determinant of a threshold matrix with one all-ones row agrees
with the determinant of the corresponding equality matrix. -/
namespace FixedRank.Series
variable {d : ℕ}

/-- Equal nonnegative truncations give identical rows. -/
private theorem threshold_repeat (x : Fin (d+1) → ℤ) {i j : Fin (d+1)}
    (hne : i ≠ j) (he : (x i).toNat = (x j).toNat) :
    (∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ k, x k ≤ ((σ k).val : ℤ) then (Equiv.Perm.sign σ : ℤ) else 0) = 0 := by
  have hk (k : Fin (d+1)) : (x (Equiv.swap i j k)).toNat = (x k).toNat := by
    by_cases hi : k = i
    · rw [hi, Equiv.swap_apply_left, he]
    by_cases hj : k = j
    · rw [hj, Equiv.swap_apply_right, he]
    rw [Equiv.swap_apply_of_ne_of_ne hi hj]
  have hmove (σ : Equiv.Perm (Fin (d+1))) (h : ∀ k, x k ≤ ((σ k).val : ℤ)) :
      ∀ k, x k ≤ (((σ * Equiv.swap i j) k).val : ℤ) := by
    intro k
    have hk' := hk k
    have h' := h (Equiv.swap i j k)
    rw [Equiv.Perm.mul_apply]
    omega
  refine sum_eq_zero_of_invol_neg _ (fun σ => σ * Equiv.swap i j) ?_ ?_
  · intro σ
    show σ * Equiv.swap i j * Equiv.swap i j = σ
    rw [mul_assoc, Equiv.swap_mul_self, mul_one]
  · intro σ
    have hiff : (∀ k, x k ≤ (((σ * Equiv.swap i j) k).val : ℤ)) ↔
        (∀ k, x k ≤ ((σ k).val : ℤ)) := by
      refine ⟨fun h => ?_, hmove σ⟩
      have hh := hmove (σ * Equiv.swap i j) h
      rwa [mul_assoc, Equiv.swap_mul_self, mul_one] at hh
    simp only [hiff, Equiv.Perm.sign_mul, Equiv.Perm.sign_swap hne]
    split <;> simp

private theorem clipped_unique (x : Fin (d+1) → ℤ)
    (hinj : Function.Injective (fun i => (x i).toNat))
    (σ : Equiv.Perm (Fin (d+1))) (h : ∀ i, x i ≤ ((σ i).val : ℤ)) :
    ∀ i, (x i).toNat = (σ i).val := by
  have hle (i : Fin (d+1)) : (x i).toNat ≤ (σ i).val := by
    have := h i
    omega
  let f : Fin (d+1) → Fin (d+1) := fun i => ⟨(x i).toNat, (hle i).trans_lt (σ i).isLt⟩
  have hf : Function.Injective f := fun _ _ h' => hinj (congrArg Fin.val h')
  let τ := Equiv.ofBijective f hf.bijective_of_finite
  have hs : (∑ i, (x i).toNat) = ∑ i, (σ i).val :=
    (Equiv.sum_comp τ (fun i => i.val)).trans (Equiv.sum_comp σ (fun i => i.val)).symm
  have heq := (Finset.sum_eq_sum_iff_of_le (s := Finset.univ)
    (f := fun i => (x i).toNat) (g := fun i => (σ i).val)
    (fun i _ => hle i)).mp hs
  exact fun i => heq i (Finset.mem_univ i)

theorem clipped_det {d : ℕ} (x : Fin (d+1) → ℤ) :
    (∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ i, x i ≤ ((σ i).val : ℤ) then (Equiv.Perm.sign σ : ℤ) else 0) =
    ∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ i, (x i).toNat = (σ i).val then (Equiv.Perm.sign σ : ℤ) else 0 := by
  by_cases hinj : Function.Injective (fun i => (x i).toNat)
  · refine Finset.sum_congr rfl fun σ _ => ?_
    have hiff : (∀ i, x i ≤ ((σ i).val : ℤ)) ↔ (∀ i, (x i).toNat = (σ i).val) :=
      ⟨clipped_unique x hinj σ, fun h i => by have := h i; omega⟩
    simp only [hiff]
  · obtain ⟨i, j, he, hne⟩ : ∃ i j, (x i).toNat = (x j).toNat ∧ i ≠ j := by
      by_contra hn
      apply hinj
      intro i j he
      by_contra hne
      exact hn ⟨i, j, he, hne⟩
    rw [threshold_repeat x hne he]
    symm
    refine Finset.sum_eq_zero fun σ _ => ite_eq_right (fun h => hne (σ.injective ?_))
    apply Fin.ext
    have hi := h i
    have hj := h j
    omega

theorem threshold_det {d : ℕ} (x : Fin (d+1) → ℤ) (h0 : x 0 = 0) :
    (∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ i, x i ≤ ((σ i).val : ℤ) then (Equiv.Perm.sign σ : ℤ) else 0) =
    ∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ i, x i = ((σ i).val : ℤ) then (Equiv.Perm.sign σ : ℤ) else 0 := by
  rw [clipped_det]
  refine Finset.sum_congr rfl fun σ _ => ?_
  have hiff : (∀ i, (x i).toNat = (σ i).val) ↔ (∀ i, x i = ((σ i).val : ℤ)) := by
    constructor
    · intro h i
      have hv := h i
      have hz := h 0
      by_cases he : i = 0
      · subst i; omega
      · have hi := σ.injective.ne he
        omega
    · intro h i
      rw [h i,Int.toNat_natCast]
  simp only [hiff]

end FixedRank.Series
