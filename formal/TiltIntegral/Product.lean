import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A finite product of complex numbers each close to one is itself
close to one, with an explicit error bound. -/

namespace FixedRank.TiltIntegral

open Finset

theorem product_bound {ι : Type*} (S : Finset ι) (z : ι → ℂ) {D : ℝ} (hD : 0 ≤ D)
    (hz : ∀ i ∈ S, ‖z i - 1‖ ≤ D) :
    ‖∏ i ∈ S, z i‖ ≤ (1+D)^S.card := by
  have hzi : ∀ i ∈ S, ‖z i‖ ≤ 1 + D := by
    intro i hi
    have h := hz i hi
    calc ‖z i‖ = ‖(z i - 1) + 1‖ := by rw [sub_add_cancel]
      _ ≤ ‖z i - 1‖ + ‖(1:ℂ)‖ := norm_add_le _ _
      _ ≤ 1 + D := by rw [norm_one]; linarith
  have key : ∀ s : Finset ι, (∀ i ∈ s, ‖z i‖ ≤ 1 + D) →
      ‖∏ i ∈ s, z i‖ ≤ (1+D)^s.card := by
    intro s
    induction s using Finset.cons_induction with
    | empty =>
      intro _
      simp
    | cons a s ha ih =>
      intro h
      have h1 : ‖z a‖ ≤ 1 + D := h a (by simp)
      have h2 : ‖∏ i ∈ s, z i‖ ≤ (1+D)^s.card :=
        ih (fun i hi => h i (by simp [hi]))
      rw [Finset.prod_cons, Finset.card_cons, norm_mul, pow_succ']
      exact mul_le_mul h1 h2 (norm_nonneg _) (by linarith)
  exact key S hzi

theorem product_error {ι : Type*} (S : Finset ι) (z : ι → ℂ) {D : ℝ} (hD : 0 ≤ D)
    (hz : ∀ i ∈ S, ‖z i - 1‖ ≤ D) :
    ‖∏ i ∈ S, z i - 1‖ ≤ (S.card:ℝ) * D * (1+D)^S.card := by
  have key : ∀ s : Finset ι, (∀ i ∈ s, ‖z i - 1‖ ≤ D) →
      ‖∏ i ∈ s, z i - 1‖ ≤ (s.card:ℝ) * D * (1+D)^s.card := by
    intro s
    induction s using Finset.cons_induction with
    | empty =>
      intro _
      simp
    | cons a s ha ih =>
      intro h
      have hs : ∀ i ∈ s, ‖z i - 1‖ ≤ D := fun i hi => h i (by simp [hi])
      have ha' : ‖z a - 1‖ ≤ D := h a (by simp)
      have hP : ‖∏ i ∈ s, z i‖ ≤ (1+D)^s.card := product_bound s z hD hs
      have ih' : ‖∏ i ∈ s, z i - 1‖ ≤ (s.card:ℝ) * D * (1+D)^s.card := ih hs
      have hpow : (1+D)^s.card ≤ (1+D)^(s.card+1) :=
        pow_le_pow_right₀ (by linarith) (Nat.le_succ _)
      rw [Finset.prod_cons, Finset.card_cons, Nat.cast_succ]
      calc ‖z a * ∏ i ∈ s, z i - 1‖
          = ‖(z a - 1) * ∏ i ∈ s, z i + (∏ i ∈ s, z i - 1)‖ := by
            congr 1
            ring
        _ ≤ ‖(z a - 1) * ∏ i ∈ s, z i‖ + ‖∏ i ∈ s, z i - 1‖ := norm_add_le _ _
        _ = ‖z a - 1‖ * ‖∏ i ∈ s, z i‖ + ‖∏ i ∈ s, z i - 1‖ := by rw [norm_mul]
        _ ≤ D * (1+D)^s.card + (s.card:ℝ) * D * (1+D)^s.card :=
            add_le_add (mul_le_mul ha' hP (norm_nonneg _) hD) ih'
        _ = ((s.card:ℝ) + 1) * D * (1+D)^s.card := by ring
        _ ≤ ((s.card:ℝ) + 1) * D * (1+D)^(s.card+1) :=
            mul_le_mul_of_nonneg_left hpow (mul_nonneg (by positivity) hD)
  exact key S hz

end FixedRank.TiltIntegral

