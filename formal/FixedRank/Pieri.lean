import FixedRank.Schur
import Mathlib.GroupTheory.Perm.Sign
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace FixedRank

/-- A sum over a finite type vanishes if an involution negates the summand. -/
theorem sum_eq_zero_of_invol_neg {α : Type*} [Fintype α] (F : α → ℤ) (g : α → α)
    (hg : Function.Involutive g) (h : ∀ x, F (g x) = -F x) : ∑ x, F x = 0 := by
  have h1 : ∑ x, F (g x) = ∑ x, F x :=
    Fintype.sum_bijective g hg.bijective (fun x => F (g x)) F (fun _ => rfl)
  have h2 : ∑ x, F (g x) = -∑ x, F x := by
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl (fun x _ => h x)
  linarith

theorem pieri_cancel (n : ℕ) (u v : Fin (n + 1) → ℤ) (hu : StrictAnti u) (hv : StrictAnti v)
    (hsum : ∑ i, u i - ∑ i, v i > u 0) (hlow : ∀ i : Fin (n + 1), -(i.val : ℤ) ≤ v i) :
    ∑ σ : Equiv.Perm (Fin (n + 1)),
      (if ∀ i, v (σ i) ≤ u i then ((Equiv.Perm.sign σ : ℤˣ) : ℤ) else 0) = 0 := by
  -- Step 1: the sum condition forces some j < n with v j ≤ u (j+1).
  have hex : ∃ j : ℕ, ∃ hj : j < n, v ⟨j, by omega⟩ ≤ u ⟨j + 1, by omega⟩ := by
    by_contra hne
    have hne' : ∀ (j : ℕ) (hj : j < n), u ⟨j + 1, by omega⟩ < v ⟨j, by omega⟩ := by
      intro j hj
      by_contra h
      exact hne ⟨j, hj, not_lt.mp h⟩
    have h1 : ∀ i : Fin n, u i.succ + 1 ≤ v i.castSucc := by
      intro i
      have h := hne' i.val i.isLt
      have e1 : i.castSucc = (⟨i.val, by have := i.isLt; omega⟩ : Fin (n + 1)) :=
        Fin.ext (by simp)
      have e2 : i.succ = (⟨i.val + 1, by have := i.isLt; omega⟩ : Fin (n + 1)) :=
        Fin.ext (by simp)
      rw [e1, e2]
      exact Int.add_one_le_of_lt h
    have hsv : ∑ i : Fin n, (u i.succ + 1) ≤ ∑ i : Fin n, v i.castSucc :=
      Finset.sum_le_sum (fun i _ => h1 i)
    have hsplit : ∑ i : Fin n, (u i.succ + 1) = ∑ i : Fin n, u i.succ + (n : ℤ) := by
      rw [Finset.sum_add_distrib]
      simp
    have eu : ∑ i, u i = u 0 + ∑ i : Fin n, u i.succ := Fin.sum_univ_succ u
    have ev : ∑ i, v i = ∑ i : Fin n, v i.castSucc + v (Fin.last n) :=
      Fin.sum_univ_castSucc v
    have hl : -(n : ℤ) ≤ v (Fin.last n) := by
      have := hlow (Fin.last n)
      rwa [Fin.val_last] at this
    linarith
  -- Step 2: take the FIRST such j.
  obtain ⟨j, hjn, hjv, hmin⟩ : ∃ j : ℕ, ∃ hj : j < n, v ⟨j, by omega⟩ ≤ u ⟨j + 1, by omega⟩ ∧
      ∀ (k : ℕ) (hk : k < j), u ⟨k + 1, by omega⟩ < v ⟨k, by omega⟩ := by
    classical
    obtain ⟨h1, h2⟩ := Nat.find_spec hex
    refine ⟨Nat.find hex, h1, h2, ?_⟩
    intro k hk
    have hk' := Nat.find_min hex hk
    by_contra h
    exact hk' ⟨by omega, not_lt.mp h⟩
  let a : Fin (n+1) := ⟨j,by omega⟩
  let b : Fin (n+1) := ⟨j+1,by omega⟩
  have ha : a.val = j := rfl
  have hb : b.val = j+1 := rfl
  have hvab : v a ≤ u b := hjv
  have hab : a ≠ b := by
    intro h
    have := congrArg Fin.val h
    omega
  have hba : u b ≤ u a := hu.antitone (Fin.le_def.mpr (by omega))
  -- Step 3: the eligible entries agree for both rows.
  have key : ∀ k : Fin (n + 1), (v k ≤ u a ↔ v k ≤ u b) := by
    intro k
    by_cases hk : k.val < j
    · obtain ⟨c, hc⟩ : ∃ c : Fin (n + 1), c.val = k.val + 1 := ⟨⟨k.val + 1, by omega⟩, rfl⟩
      have h1 : u c < v k := by
        have e : c = ⟨k.val + 1, by omega⟩ := Fin.ext hc
        rw [e]
        exact hmin k.val hk
      have h2 : u a ≤ u c := hu.antitone (Fin.le_def.mpr (by omega))
      constructor <;> intro h <;> linarith
    · have h1 : v k ≤ v a := hv.antitone (Fin.le_def.mpr (by omega))
      constructor <;> intro _ <;> linarith
  -- Step 4: precomposing with the transposition (a b) preserves eligibility.
  have hmono : ∀ ρ : Equiv.Perm (Fin (n + 1)),
      (∀ i, v (ρ i) ≤ u i) → ∀ i, v (ρ (Equiv.swap a b i)) ≤ u i := by
    intro ρ H i
    by_cases hia : i = a
    · rw [hia, Equiv.swap_apply_left]
      exact (key (ρ b)).2 (H b)
    · by_cases hib : i = b
      · rw [hib, Equiv.swap_apply_right]
        exact (key (ρ a)).1 (H a)
      · rw [Equiv.swap_apply_of_ne_of_ne hia hib]
        exact H i
  have hiff : ∀ σ : Equiv.Perm (Fin (n + 1)),
      (∀ i, v ((σ * Equiv.swap a b) i) ≤ u i) ↔ (∀ i, v (σ i) ≤ u i) := by
    intro σ
    constructor
    · intro H i
      have h := hmono (σ * Equiv.swap a b) H i
      rwa [Equiv.Perm.mul_apply, Equiv.swap_apply_self] at h
    · intro H i
      exact hmono σ H i
  have hsign : ∀ σ : Equiv.Perm (Fin (n + 1)),
      ((Equiv.Perm.sign (σ * Equiv.swap a b) : ℤˣ) : ℤ) = -((Equiv.Perm.sign σ : ℤˣ) : ℤ) := by
    intro σ
    rw [Equiv.Perm.sign_mul, Equiv.Perm.sign_swap hab]
    simp
  -- Step 5: cancellation.
  refine sum_eq_zero_of_invol_neg _ (fun σ => σ * Equiv.swap a b) ?_ ?_
  · intro σ
    show σ * Equiv.swap a b * Equiv.swap a b = σ
    rw [mul_assoc, Equiv.swap_mul_self, mul_one]
  · intro σ
    show (if ∀ i, v ((σ * Equiv.swap a b) i) ≤ u i then
        ((Equiv.Perm.sign (σ * Equiv.swap a b) : ℤˣ) : ℤ) else 0) =
      -(if ∀ i, v (σ i) ≤ u i then ((Equiv.Perm.sign σ : ℤˣ) : ℤ) else 0)
    by_cases h : ∀ i, v (σ i) ≤ u i
    · simp only [hiff σ,h,forall_const,↓reduceIte,hsign σ]
    · simp only [hiff σ,h,↓reduceIte,neg_zero]

end FixedRank

namespace FixedRank

/-- A single complete symmetric function times a Schur numerator.
The test at each permutation says that the exponent difference is
nonnegative, and the degree equation fixes the total weight. -/
noncomputable def horizontalTerm {d : ℕ} (j : ℕ) (l m : Shape d) : ℤ :=
  if mass l = mass m + j then
    ∑ σ : Equiv.Perm (Fin (d+1)),
      if ∀ i, shifted m (σ i) ≤ shifted l i then (Equiv.Perm.sign σ : ℤ) else 0
  else 0

theorem horizontal_zero {d j : ℕ} {l m : Shape d} (hl : Antitone l) (hm : Antitone m)
    (hj : l 0 < j) : horizontalTerm j l m = 0 := by
  unfold horizontalTerm
  split
  next h =>
    refine pieri_cancel d (shifted l) (shifted m) (shifted_strict hl) (shifted_strict hm) ?_ ?_
    · have hc (p : Shape d) : (∑ i, shifted p i) =
          (mass p : ℤ) - ∑ i : Fin (d+1), (i.val : ℤ) := by
        simp [mass,shifted,Finset.sum_sub_distrib]
      rw [hc,hc]
      simp only [shifted,Fin.val_zero,Nat.cast_zero]
      omega
    · intro i
      unfold shifted
      omega
  next => rfl

end FixedRank
