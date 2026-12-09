import Saddle.Alphabet
import Mathlib.Tactic.Ring

/-! Discrete summation by parts on the full homogeneous monomial simplex.
Moving one unit from coordinate i to coordinate j is a bijection between
the two positive-coordinate subsets, so no boundary term is lost. -/
namespace FixedRank.Moments
open Finset Saddle
noncomputable section
variable {n g : ℕ}

private def stepPower (k : Cell n g) (i j t : Fin n) : ℕ :=
  (power k t - (if t = i then 1 else 0)) + (if t = j then 1 else 0)

private theorem step_balance (k : Cell n g) (i j : Fin n) (hi : 0 < power k i) (t : Fin n) :
    stepPower k i j t + (if t = i then 1 else 0) =
      power k t + (if t = j then 1 else 0) := by
  by_cases h : t = i
  · subst t
    unfold stepPower
    rw [ite_eq_left rfl]
    omega
  · simp [stepPower, h]

private theorem step_total (k : Cell n g) (i j : Fin n) (hi : 0 < power k i) :
    (∑ t, stepPower k i j t) = g := by
  have h : (∑ t, (stepPower k i j t + (if t = i then 1 else 0))) =
      ∑ t, (power k t + (if t = j then 1 else 0)) :=
    sum_congr rfl fun t _ => step_balance k i j hi t
  simpa [sum_add_distrib, power_sum] using h

def transfer (k : Cell n g) (i j : Fin n) (hi : 0 < power k i) : Cell n g :=
  ⟨fun t => ⟨stepPower k i j t, Nat.lt_succ_of_le
    ((single_le_sum (fun s _ => Nat.zero_le (stepPower k i j s)) (mem_univ t)).trans_eq
      (step_total k i j hi))⟩, step_total k i j hi⟩

theorem transfer_balance (k : Cell n g) (i j : Fin n) (hi : 0 < power k i) (t : Fin n) :
    power (transfer k i j hi) t + (if t = i then 1 else 0) =
      power k t + (if t = j then 1 else 0) :=
  step_balance k i j hi t

theorem transfer_pos (k : Cell n g) (i j : Fin n) (hi : 0 < power k i) :
    0 < power (transfer k i j hi) j := by
  change 0 < stepPower k i j j
  simp [stepPower]

theorem transfer_reverse (k : Cell n g) (i j : Fin n) (hi : 0 < power k i)
    (hj : 0 < power (transfer k i j hi) j) : transfer (transfer k i j hi) j i hj = k := by
  apply Subtype.ext
  funext t
  apply Fin.ext
  change power (transfer (transfer k i j hi) j i hj) t = power k t
  have h₁ := transfer_balance k i j hi t
  have h₂ := transfer_balance (transfer k i j hi) j i hj t
  omega

/-- A divergence identity for two functions vanishing on the appropriate faces. -/
theorem sum_transfer {A : Type*} [AddCommMonoid A] (i j : Fin n) (F G : Cell n g → A)
    (hF : ∀ k, power k i = 0 → F k = 0) (hG : ∀ k, power k j = 0 → G k = 0)
    (h : ∀ k (hi : 0 < power k i), F k = G (transfer k i j hi)) :
    (∑ k, F k) = ∑ k, G k := by
  calc
    _ = ∑ k with 0 < power k i, F k := by
      symm
      apply sum_subset (filter_subset _ _)
      intro k hk hn
      exact hF k (Nat.eq_zero_of_not_pos fun hp => hn (mem_filter.mpr ⟨hk, hp⟩))
    _ = ∑ k with 0 < power k j, G k := by
      refine sum_bij' (fun k hk => transfer k i j (mem_filter.mp hk).2)
        (fun k hk => transfer k j i (mem_filter.mp hk).2) ?_ ?_ ?_ ?_ ?_
      · exact fun k hk => mem_filter.mpr ⟨mem_univ _, transfer_pos k i j (mem_filter.mp hk).2⟩
      · exact fun k hk => mem_filter.mpr ⟨mem_univ _, transfer_pos k j i (mem_filter.mp hk).2⟩
      · exact fun k hk => transfer_reverse k i j (mem_filter.mp hk).2
          (transfer_pos k i j (mem_filter.mp hk).2)
      · exact fun k hk => transfer_reverse k j i (mem_filter.mp hk).2
          (transfer_pos k j i (mem_filter.mp hk).2)
      · exact fun k hk => h k (mem_filter.mp hk).2
    _ = _ := by
      apply sum_subset (filter_subset _ _)
      intro k hk hn
      exact hG k (Nat.eq_zero_of_not_pos fun hp => hn (mem_filter.mpr ⟨hk, hp⟩))

theorem power_square_sum (g : ℕ) {i j : Fin n} (hij : i ≠ j) :
    (∑ k : Cell n g, (power k i : ℝ)^2) = (∑ k : Cell n g, (power k i : ℝ)) +
      2 * ∑ k : Cell n g, (power k i : ℝ) * (power k j : ℝ) := by
  let F (k : Cell n g) := (power k i : ℝ) * ((power k i : ℝ) - 1) * ((power k j : ℝ) + 1)
  let G (k : Cell n g) := ((power k i : ℝ) + 1) * (power k i : ℝ) * (power k j : ℝ)
  have hsum : (∑ k, F k) = ∑ k, G k := by
    apply sum_transfer i j F G
    · intro k hk
      simp [F, hk]
    · intro k hk
      simp [G, hk]
    · intro k hi
      have h₁ := transfer_balance k i j hi i
      have h₂ := transfer_balance k i j hi j
      simp [hij, hij.symm] at h₁ h₂
      have hi' : (power (transfer k i j hi) i : ℝ) + 1 = (power k i : ℝ) := by exact_mod_cast h₁
      have hj' : (power (transfer k i j hi) j : ℝ) = (power k j : ℝ) + 1 := by exact_mod_cast h₂
      dsimp only [F, G]
      rw [← hi', hj']
      ring
  apply sub_eq_zero.mp
  rw [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
  calc
    _ = ∑ k, (F k - G k) := by
      refine sum_congr rfl fun k _ => ?_
      dsimp only [F, G]
      ring
    _ = 0 := by rw [sum_sub_distrib, hsum, sub_self]

end
end FixedRank.Moments
