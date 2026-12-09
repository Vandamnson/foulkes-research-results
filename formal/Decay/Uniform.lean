import Decay.Constants
import Decay.Single
import Cycles.Independent

/-! The true plethysm characteristic function and the error from
replacing its letters by independent uniform draws decay on the same
angular scale. We use the maximum absolute free angle. -/
namespace FixedRank.Decay
open Finset Extraction Cycles
noncomputable section
variable {d g a A : ℕ}

def actual (a g : ℕ) (θ : Fin (d+1) → ℝ) : ℂ :=
  tiltedCharacter a g (fun _ => 1) (Fin.cons 0 θ) / (H a g (fun _ : Fin (d+2) => 1) : ℂ)

def independent (a g : ℕ) (θ : Fin (d+1) → ℝ) : ℂ :=
  single (letterWave g (Fin.cons 0 θ)) ^ a

def radius (θ : Fin (d+1) → ℝ) : ℝ :=
  univ.sup' univ_nonempty (fun i => |θ i|)

theorem radius_le (θ : Fin (d+1) → ℝ) (i : Fin (d+1)) : |θ i| ≤ radius θ :=
  le_sup' (fun j => |θ j|) (mem_univ i)

theorem radius_nonneg (θ : Fin (d+1) → ℝ) : 0 ≤ radius θ :=
  (abs_nonneg _).trans (radius_le θ 0)

theorem radius_attained (θ : Fin (d+1) → ℝ) : ∃ j, radius θ = |θ j| := by
  obtain ⟨j,_,hj⟩ := exists_mem_eq_sup' univ_nonempty (fun i => |θ i|)
  exact ⟨j,hj⟩

def envelope (d A a g : ℕ) (r : ℝ) : ℝ :=
  Real.exp (cost d A) * Real.exp (-((a:ℝ) * loss d g r))

theorem ordinary_decay (hd : 1 ≤ d) (hg : threshold d A ≤ g) (ha : a ≤ A*g)
    (θ : Fin (d+1) → ℝ) (hθ : ∀ i, |θ i| ≤ Real.pi) :
    ‖actual a g θ‖ ≤ envelope d A a g (radius θ) ∧
    ‖actual a g θ - independent a g θ‖ ≤
      4 * cost d A * (g:ℝ) * radius θ * envelope d A a g (radius θ) := by
  obtain ⟨hg',ha',hK⟩ := ratio_bounds hd hg ha
  obtain ⟨j,hj⟩ := radius_attained θ
  have hs : ‖single (letterWave g (Fin.cons 0 θ))‖ ≤ 1 - loss d g (radius θ) := by
    rw [hj, loss, abs_abs]
    exact letter_deficit hg' θ j (hθ j)
  have hφ : ∀ i, |(Fin.cons 0 θ : Fin (d+2) → ℝ) i| ≤ radius θ := by
    intro i
    refine Fin.cases ?_ (fun k => ?_) i
    · simpa only [Fin.cons_zero, abs_zero] using radius_nonneg θ
    · simpa only [Fin.cons_succ] using radius_le θ k
  obtain ⟨hb,he⟩ := ordinary_iid a g _ hφ hs (loss_le _ _ _) ha' hK
  let M := H a g (fun _ : Fin (d+2) => 1)
  have hM := H_pos a g (fun _ : Fin (d+2) => 1) (fun _ => zero_lt_one)
  have hn := Complex.ofReal_ne_zero.mpr hM.ne'
  constructor
  · unfold actual
    rw [norm_div, Complex.norm_of_nonneg hM.le, div_le_iff₀ hM, mul_comm]
    exact hb
  · unfold actual independent
    rw [div_sub' hn, norm_div, Complex.norm_of_nonneg hM.le, div_le_iff₀ hM]
    refine le_trans ?_ (le_of_eq (show 4 * cost d A * (g:ℝ) * radius θ *
        (M * envelope d A a g (radius θ)) =
        4 * cost d A * (g:ℝ) * radius θ * envelope d A a g (radius θ) * M by ring))
    exact he

theorem uniform_decay (d A : ℕ) (hd : 1 ≤ d) :
    ∀ᶠ g : ℕ in Filter.atTop, ∀ a : ℕ, a ≤ A*g → ∀ θ : Fin (d+1) → ℝ,
      (∀ i, |θ i| ≤ Real.pi) →
      ‖actual a g θ‖ ≤ envelope d A a g (radius θ) ∧
      ‖actual a g θ - independent a g θ‖ ≤
        4 * cost d A * (g:ℝ) * radius θ * envelope d A a g (radius θ) := by
  filter_upwards [Filter.eventually_ge_atTop (threshold d A)] with g hg
  exact fun _ ha θ hθ => ordinary_decay hd hg ha θ hθ

end
end FixedRank.Decay
