import WeightedCycles.Envelope
import Decay.Uniform
import Extraction.Density

/-! A pointwise approximation on positive nonuniform radii. A common
lower bound on monomial weights transfers the angular loss, and the
real plethysm character is the normalizing constant. -/
namespace FixedRank.WeightedCycles
open Finset Extraction Conditioned Cycles Decay
open Concentration (Letters)
noncomputable section
variable {d a g : ℕ}

theorem weighted_character (x φ : Fin (d+2) → ℝ) (a g : ℕ) :
    cChar (weighted (basisWeight x) (letterWave g φ)) a = tiltedCharacter a g x φ := by
  unfold weighted letterWave
  simpa only [Complex.ofReal_one, one_mul, one_pow] using
    cChar_tilted 1 x φ a g

theorem ordinary_iid {x : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (hx : ∀ v : Letters d g, c ≤ basisWeight x v ∧ basisWeight x v ≤ 1)
    (hg : d+2 ≤ g) (hM : 4*(a:ℝ) ≤ total (@basisWeight d g x))
    (hK : 9*(a:ℝ)^2 ≤ K * total (@basisWeight d g x))
    (θ : Fin (d+1) → ℝ) (hθ : ∀ i, |θ i| ≤ Real.pi) :
    let φ := (Fin.cons 0 θ : Fin (d+2) → ℝ)
    let z := mean (basisWeight x) (letterWave g φ)
    ‖tiltedCharacter a g x φ - z^a * (H a g x:ℂ)‖ ≤
      (2 * ((g:ℝ)*radius θ)) * (Real.exp K * Real.exp (-((a:ℝ) * (c * loss d g (radius θ))))) *
        H a g x := by
  intro φ z
  let r := @basisWeight d g x
  let w := letterWave g φ
  let v₀ : Letters d g := ⟨fun _ => 0, by simp⟩
  let _ : Nonempty (Letters d g) := ⟨v₀⟩
  have hr : ∀ v, 0 ≤ r v := fun v => hc.le.trans (hx v).1
  have hc1 := (hx v₀).1.trans (hx v₀).2
  have hp : 0 < total r := sum_pos (fun v _ => hc.trans_le (hx v).1) univ_nonempty
  have hw : ∀ v, ‖w v‖ ≤ 1 := fun v => (norm_letterWave g φ v).le
  have hφ (i : Fin (d+2)) : |φ i| ≤ radius θ := by
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [φ, Fin.cons_zero, abs_zero] using radius_nonneg θ
    · simpa only [φ, Fin.cons_succ] using radius_le θ j
  have hδ : 0 ≤ (g:ℝ)*radius θ := mul_nonneg (Nat.cast_nonneg _) (radius_nonneg _)
  have ho (v : Letters d g) : ‖w v - 1‖ ≤ (g:ℝ)*radius θ := letterWave_sub_one_le g φ v hφ
  have hz : ‖z - 1‖ ≤ (g:ℝ)*radius θ := mean_displacement hr hp ho
  have hd (v : Letters d g) : ‖w v - z‖ ≤ 2 * ((g:ℝ)*radius θ) := by
    have h := dist_triangle (w v) 1 z
    rw [dist_comm 1 z] at h
    simp only [dist_eq_norm_sub] at h
    linarith only [h, ho v, hz]
  obtain ⟨j,hj⟩ := radius_attained θ
  have hl : ‖single w‖ ≤ 1 - loss d g (radius θ) := by
    rw [hj, loss, abs_abs]
    exact letter_deficit hg θ j (hθ j)
  have h0 : 0 ≤ loss d g (radius θ) := mul_nonneg (rate_pos _).le (sq_nonneg _)
  have hs : ‖z‖ ≤ 1 - c * loss d g (radius θ) := deficit hc.le hx hp hw h0 hl
  have he := iid a hr (fun v => (hx v).2) hw
    ((mul_le_of_le_one_left h0 hc1).trans (loss_le _ _ _)) hs (by positivity) hd hp hM hK
  rw [← weighted_character]
  exact he

end
end FixedRank.WeightedCycles
