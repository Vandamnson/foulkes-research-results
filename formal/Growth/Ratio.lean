import Growth.Step

/-! A linear lower bound on the dimension ratio throughout the comparable
range. Only the first increase of the larger degree is needed for this
gain. The remaining increases preserve it. -/
namespace FixedRank.Growth
open Decay
noncomputable section
variable {d a g b A : ℕ}

def charge (d A : ℕ) : ℝ := Real.exp ((d:ℝ)+1) * ((A:ℝ) * (factor d:ℝ)^2)

theorem charge_pos (d : ℕ) (hA : 1 ≤ A) : 0 < charge d A := by
  have ha : 0 < (A:ℝ) := Nat.cast_pos.mpr hA
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  unfold charge
  positivity

theorem gain_step (hd : 1 ≤ d) (ha : d+2 ≤ a) (hag : a ≤ g) (hg : g+1 ≤ A*a)
    (h : dim d a g ≤ dim d g a) :
    (a:ℝ) * dim d a (g+1) ≤ charge d A * dim d (g+1) a := by
  calc
    _ ≤ (a:ℝ) * (Real.exp ((d:ℝ)+1) * dim d a g) :=
      mul_le_mul_of_nonneg_left (inner_step d hag) (Nat.cast_nonneg _)
    _ ≤ (a:ℝ) * (Real.exp ((d:ℝ)+1) * dim d g a) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h (Real.exp_pos _).le) (Nat.cast_nonneg _)
    _ = Real.exp ((d:ℝ)+1) * ((a:ℝ) * dim d g a) := mul_left_comm _ _ _
    _ ≤ _ := by
      rw [charge, mul_assoc (Real.exp _)]
      exact mul_le_mul_of_nonneg_left (outer_step hd ha hg) (Real.exp_pos _).le

theorem ratio (hd : 1 ≤ d) (ha : d+2 ≤ a) (hab : a < b) (hb : b ≤ A*a)
    (hc : charge d A ≤ a) :
    (a:ℝ) * dim d a b ≤ charge d A * dim d b a := by
  have hpos : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  change a+1 ≤ b at hab
  induction b, hab using Nat.le_induction with
  | base => exact gain_step hd ha le_rfl hb le_rfl
  | succ b h ih =>
    apply gain_step hd ha (by omega) hb
    apply le_of_mul_le_mul_left _ hpos
    exact (ih (by omega)).trans (mul_le_mul_of_nonneg_right hc (dim_nonneg _ _ _))

theorem arbitrary_gain (d A : ℕ) (hd : 1 ≤ d) (K : ℝ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      K * dim d a b ≤ dim d b a := by
  obtain ⟨M,hM⟩ := exists_nat_gt (max (charge d A) (K * charge d A))
  refine ⟨max (d+2) M, ?_⟩
  intro a b ha hab hb
  have hA : 1 ≤ A := by
    by_contra! h
    have h0 : A = 0 := by omega
    rw [h0, zero_mul] at hb
    omega
  have hc := hM.le.trans (Nat.cast_le.mpr (max_le_iff.mp ha).2)
  apply le_of_mul_le_mul_left _ (charge_pos d hA)
  rw [← mul_assoc, mul_comm (charge d A) K]
  exact (mul_le_mul_of_nonneg_right (max_le_iff.mp hc).2 (dim_nonneg _ _ _)).trans
    (ratio hd (max_le_iff.mp ha).1 hab hb (max_le_iff.mp hc).1)

end
end FixedRank.Growth
