import Central.Gaussian
import Central.Triangle
import Weighted.Replacement

/-! An integrated local approximation for the actual character at unit radii.
After keeping both angular differences per pair, the approximation still
saves an inverse square root of the count. Both degree ratios are bounded. -/
namespace FixedRank.Central
open Decay Weighted
noncomputable section

theorem gaussian_replacement (d A : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → d+2 ≤ g → g ≤ A*a →
      weighted d (fun θ => independent a g θ - gaussian a g θ) *
        scale d a g ^ order d * Real.sqrt a ≤ C := by
  obtain ⟨C,hC,h⟩ := weighted_power d A 3
  refine ⟨1 + 48 * (factor d:ℝ)^3 * Real.exp 1 * C, by positivity, ?_⟩
  intro a g ha hg hga
  let F := fun θ : Fin (d+1) → ℝ => independent a g θ - gaussian a g θ
  let b := (a:ℝ) * 48 * (g:ℝ)^3 * Real.exp 1
  have he : ∀ θ, (∀ i, |θ i| ≤ Real.pi) →
      ‖F θ‖ ≤ b * radius θ^3 * envelope d A a g (radius θ) := by
    intro θ hθ
    have ht := independent_gaussian a g hg θ hθ
    have h1 : 1 ≤ Real.exp (cost d A) := Real.one_le_exp_iff.mpr (cost_nonneg d A)
    refine ht.trans ?_
    have hr := radius_nonneg θ
    unfold envelope
    calc
      _ = b * radius θ^3 * (1 * Real.exp (-((a:ℝ)*loss d g (radius θ)))) := by unfold b; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right h1 (Real.exp_pos _).le)
        (by unfold b; positivity)
  have hb := h a g ha hg hga b (by unfold b; positivity) F he
  have hw : 0 < (width d g:ℝ) := Nat.cast_pos.mpr (width_pos hg)
  have hap : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hgw : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover hg)
  have hs : scale d a g ^ 3 = (width d g:ℝ)^3 * (a:ℝ) * Real.sqrt a := by
    rw [scale, mul_pow, pow_succ (Real.sqrt a) 2, Real.sq_sqrt hap.le, mul_assoc]
  apply le_trans _ (le_add_of_nonneg_left zero_le_one)
  apply (mul_le_mul_iff_left₀ (show 0 < (width d g:ℝ)^3 * (a:ℝ) by positivity)).mp
  calc
    _ = weighted d F * scale d a g ^ (order d + 3) := by
      change weighted d F * _ * _ * _ = _
      rw [pow_add, hs]
      ring
    _ ≤ _ := hb
    _ ≤ (a:ℝ) * 48 * ((factor d:ℝ) * (width d g:ℝ))^3 * Real.exp 1 * C := by
      unfold b
      gcongr
    _ = _ := by ring

theorem integrated_gaussian (d A : ℕ) (hd : 1 ≤ d) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → threshold d A ≤ g → a ≤ A*g → g ≤ A*a →
      weighted d (fun θ => actual a g θ - gaussian a g θ) *
        scale d a g ^ order d * Real.sqrt a ≤ C := by
  obtain ⟨B,hB,h⟩ := replacement d A hd
  obtain ⟨C,hC,k⟩ := gaussian_replacement d A
  refine ⟨B+C,add_pos hB hC,?_⟩
  intro a g ha hg hag hga
  have hg' := (ratio_bounds hd hg hag).1
  have ht := weighted_triangle (continuous_actual d a g) (continuous_independent d a g)
    (continuous_gaussian d a g)
  have hs := scale_pos ha hg'
  refine (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right ht
    (pow_pos hs _).le) (Real.sqrt_nonneg _)).trans ?_
  rw [add_mul, add_mul]
  exact add_le_add (h a g ha hg hag hga) (k a g ha hg' hga)

end
end FixedRank.Central
