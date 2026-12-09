import Weighted.Power
import Weighted.Angular

/-! The integrated cost of replacing the actual character by independent
draws, with both angular factors retained. The bound is uniform in the
shape. It gains an inverse square root of the count beyond the natural
volume and angular powers. -/
namespace FixedRank.Weighted
open Extraction Decay Walls
noncomputable section

def order (d : ℕ) := 2 * pairs (d+2) + (d+1)

def weighted (d : ℕ) (F : (Fin (d+1) → ℝ) → ℂ) : ℝ :=
  ‖average (d+1) (fun θ =>
    ((‖F θ‖ * angularProduct (Fin.cons 0 θ : Fin (d+2) → ℝ)^2 : ℝ) : ℂ))‖

theorem weighted_power (d A m : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → d+2 ≤ g → g ≤ A*a →
      ∀ b : ℝ, 0 ≤ b → ∀ F : (Fin (d+1) → ℝ) → ℂ,
      (∀ θ, (∀ i, |θ i| ≤ Real.pi) →
        ‖F θ‖ ≤ b * radius θ^m * envelope d A a g (radius θ)) →
      weighted d F * scale d a g ^ (order d + m) ≤ b*C := by
  let k := 2 * pairs (d+2)
  obtain ⟨C,hC,h⟩ := integrate_power d A (m+k)
  refine ⟨2^k*C, by positivity, ?_⟩
  intro a g ha hg hga b hb F hF
  rw [show order d + m = m + k + (d+1) by unfold order k; omega, ← mul_assoc]
  unfold weighted
  apply h a g ha hg hga _ (by positivity)
  intro θ hθ
  rw [Complex.norm_of_nonneg (mul_nonneg (norm_nonneg _) (sq_nonneg _))]
  refine (mul_le_mul (hF θ hθ) (angular_radius θ) (sq_nonneg _)
    ((norm_nonneg _).trans (hF θ hθ))).trans ?_
  unfold k
  rw [mul_pow, pow_add]
  exact le_of_eq (by ring)

theorem replacement (d A : ℕ) (hd : 1 ≤ d) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → threshold d A ≤ g → a ≤ A*g → g ≤ A*a →
      weighted d (fun θ => actual a g θ - independent a g θ) *
        scale d a g ^ order d * Real.sqrt a ≤ C := by
  obtain ⟨C,hC,h⟩ := weighted_power d A 1
  have hc := cost_nonneg d A
  refine ⟨1 + 4 * cost d A * (factor d:ℝ) * C, by positivity, ?_⟩
  intro a g ha hg hag hga
  have hg' := (ratio_bounds hd hg hag).1
  let F := fun θ : Fin (d+1) → ℝ => actual a g θ - independent a g θ
  have hb := h a g ha hg' hga (4 * cost d A * (g:ℝ)) (by positivity) F
    (fun θ hθ => by rw [pow_one]; exact (ordinary_decay hd hg hag θ hθ).2)
  have hw : 0 < (width d g:ℝ) := Nat.cast_pos.mpr (width_pos hg')
  have hgw : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover hg')
  apply le_trans _ (le_add_of_nonneg_left zero_le_one)
  apply (mul_le_mul_iff_left₀ hw).mp
  rw [pow_succ, ← mul_assoc] at hb
  calc
    _ = weighted d F * scale d a g ^ order d * scale d a g := by
      change weighted d F * _ * _ * _ = _
      rw [mul_assoc, mul_comm (Real.sqrt a)]
      rfl
    _ ≤ _ := hb
    _ ≤ 4 * cost d A * ((factor d:ℝ) * (width d g:ℝ)) * C :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hgw (by positivity)) hC.le
    _ = _ := by ring

end
end FixedRank.Weighted
