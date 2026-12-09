import FixedRank.Horizontal

/-! The full Pieri coefficient for multiplication by a complete symmetric function. -/
namespace FixedRank
variable {d : ℕ}

/-- The skew shape `l / m` is a horizontal strip for decreasing shapes. -/
def Interlaces (l m : Shape d) : Prop :=
  (∀ i, m i ≤ l i) ∧ ∀ i : Fin d, l i.succ ≤ m i.castSucc

instance interlacesDecidable (l m : Shape d) : Decidable (Interlaces l m) := by
  unfold Interlaces
  infer_instance

private theorem pieri_bad (n : ℕ) (u v : Fin (n + 1) → ℤ)
    (hu : StrictAnti u) (hv : StrictAnti v)
    (hex : ∃ j : ℕ, ∃ hj : j < n, v ⟨j, by omega⟩ ≤ u ⟨j + 1, by omega⟩) :
    ∑ σ : Equiv.Perm (Fin (n + 1)),
      (if ∀ i, v (σ i) ≤ u i then ((Equiv.Perm.sign σ : ℤˣ) : ℤ) else 0) = 0 := by
  -- Use the first failed inequality to find two identical rows of the eligibility matrix.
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
  -- The eligible entries agree for both rows.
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
  -- Precomposing with the transposition (a b) preserves eligibility.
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
  -- Opposite signs cancel.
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

/-- With all the lower interlacing inequalities, eligible permutations can only
move each index weakly upward. Preservation of the total forces equality. -/
private theorem eligible_id {l m : Shape d} (hl : Antitone l)
    (hgap : ∀ k : Fin d, l k.succ ≤ m k.castSucc) (σ : Equiv.Perm (Fin (d+1)))
    (he : ∀ i, shifted m (σ i) ≤ shifted l i) : σ = 1 := by
  have hweak (i : Fin (d+1)) : i.val ≤ (σ i).val := by
    by_contra hn
    have hlt : (σ i).val < i.val := Nat.lt_of_not_ge hn
    let a : Fin d := ⟨(σ i).val, by have := i.isLt; omega⟩
    have ha : a.castSucc = σ i := Fin.ext rfl
    have hai : a.succ ≤ i := Fin.le_def.mpr (show (σ i).val + 1 ≤ i.val from hlt)
    have h₁ := hl hai
    have h₂ := hgap a
    rw [ha] at h₂
    have h₃ := he i
    unfold shifted at h₃
    omega
  have hs : (∑ i : Fin (d+1), i.val) = ∑ i, (σ i).val :=
    (Equiv.sum_comp σ (fun i => i.val)).symm
  have heq := (Finset.sum_eq_sum_iff_of_le (s := Finset.univ)
    (f := fun i : Fin (d+1) => i.val) (g := fun i => (σ i).val)
    (fun i _ => hweak i)).mp hs
  exact Equiv.ext fun i => Fin.ext (heq i (Finset.mem_univ i)).symm

theorem horizontal_exact (j : ℕ) (l m : Shape d) (hl : Antitone l) (hm : Antitone m) :
    horizontalTerm j l m = if mass l = mass m + j ∧ Interlaces l m then 1 else 0 := by
  by_cases hmass : mass l = mass m + j
  · unfold horizontalTerm
    rw [ite_eq_left hmass]
    by_cases hgap : ∀ i : Fin d, l i.succ ≤ m i.castSucc
    · rw [Finset.sum_eq_single (1 : Equiv.Perm (Fin (d+1)))]
      · simp [shifted, Interlaces, hmass, hgap]
      · intro σ _ hne
        exact ite_eq_right (fun h => hne (eligible_id hl hgap σ h))
      · exact fun hn => (hn (Finset.mem_univ _)).elim
    · have hn : ¬(mass l = mass m + j ∧ Interlaces l m) := fun h => hgap h.2.2
      rw [ite_eq_right hn]
      apply pieri_bad d (shifted l) (shifted m) (shifted_strict hl) (shifted_strict hm)
      obtain ⟨i, hi⟩ := Classical.not_forall.mp hgap
      refine ⟨i.val, i.isLt, ?_⟩
      change shifted m i.castSucc ≤ shifted l i.succ
      simp only [shifted, Fin.val_castSucc, Fin.val_succ]
      omega
  · simp [horizontalTerm, hmass]

end FixedRank
