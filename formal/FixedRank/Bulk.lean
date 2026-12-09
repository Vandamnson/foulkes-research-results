import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Order.Filter.AtTopBot.Field
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Final entropy comparison of §18 in fixed-bulk.tex. The transverse
variable y can grow arbitrarily fast relative to the trial scale g.
The constants c, δ and D correspond to c_d, 1/d² and d−2. -/

namespace FixedRank
open Filter Real

/-- A lower bound, affine in the trial scale g, uniform over the whole
range y/g² ≥ δ. The ordinate of the affine bound need not be positive. -/
theorem bulk_entropy_linear {c δ D : ℝ} (hc : 0 < c) (hδ : 0 < δ) (hD : 0 < D) :
    ∃ C : ℝ, ∀ g y : ℝ, 1 ≤ g → c ≤ g → D ≤ g → δ ≤ y / g^2 →
      log (1 + c * δ) / 2 * g + C ≤
        g * log (1 + c * y / g^2) - D * log (1 + y) := by
  let K := log (1 + c * δ)
  have hK : 0 < K := log_pos (lt_add_of_pos_right _ (mul_pos hc hδ))
  let ε := K / (4 * D)
  have hε : 0 < ε := div_pos hK (by positivity)
  have hs : 4 * D * ε = K := mul_div_cancel₀ _ (by positivity : 4 * D ≠ 0)
  refine ⟨D * (log c + 2 * (1 + log ε) - K), ?_⟩
  intro g y hg hcg hDg hy
  have hg₀ : 0 < g := lt_of_lt_of_le zero_lt_one hg
  have hy₀ : 0 < y := lt_of_lt_of_le (mul_pos hδ (sq_pos_of_pos hg₀))
    ((le_div_iff₀ (sq_pos_of_pos hg₀)).mp hy)
  have hlow : K ≤ log (1 + c * y / g^2) := by
    apply log_le_log (by positivity)
    rw [mul_div_assoc]
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left hy hc.le)
  have hpoly : c * (1+y) ≤ g^2 * (1 + c * y / g^2) := by
    have hgg : g ≤ g^2 := by
      rw [sq]
      exact le_mul_of_one_le_right hg₀.le hg
    rw [mul_add (g^2), mul_one, mul_div_cancel₀ _ (by positivity : g^2 ≠ 0)]
    linarith only [hcg,hgg]
  have hlog := log_le_log (by positivity) hpoly
  rw [log_mul hc.ne' (by positivity), log_mul (by positivity) (by positivity),
    log_pow, Nat.cast_ofNat] at hlog
  have ht := log_le_sub_one_of_pos (mul_pos hε hg₀)
  rw [log_mul hε.ne' hg₀.ne'] at ht
  change K / 2 * g + _ ≤ _
  linarith only [mul_le_mul_of_nonneg_left hlog hD.le,
    mul_le_mul_of_nonneg_left hlow (sub_nonneg.mpr hDg),
    mul_le_mul_of_nonneg_left ht hD.le, congrArg (fun t : ℝ => t * g) hs]

/-- In particular the gain tends to infinity with g. No upper bound
or convergence assumption on y/g² is needed. -/
theorem bulk_entropy_tendsto {α : Type*} {l : Filter α} {g y : α → ℝ}
    {c δ D : ℝ} (hc : 0 < c) (hδ : 0 < δ) (hD : 0 < D)
    (hg : Tendsto g l atTop) (hy : ∀ᶠ n in l, δ ≤ y n / (g n)^2) :
    Tendsto (fun n => g n * log (1 + c * y n / (g n)^2) - D * log (1 + y n)) l atTop := by
  obtain ⟨C,hC⟩ := bulk_entropy_linear hc hδ hD
  have hk : 0 < log (1 + c * δ) / 2 :=
    half_pos (log_pos (lt_add_of_pos_right _ (mul_pos hc hδ)))
  refine tendsto_atTop.2 fun b => ?_
  filter_upwards [tendsto_atTop.1 hg 1, tendsto_atTop.1 hg c, tendsto_atTop.1 hg D,
    tendsto_atTop.1 hg ((b-C) / (log (1+c*δ)/2)), hy] with n h₁ h₂ h₃ h₄ h₅
  exact le_trans (by linarith only [(div_le_iff₀ hk).mp h₄]) (hC _ _ h₁ h₂ h₃ h₅)

/-- The trial scale chosen in the unbounded-density argument. -/
noncomputable def bulkTrialScale (d y L : ℝ) : ℝ :=
  min (d * √y) ((1 - 1/d) * L)

/-- The exact expression in the final paragraph of §18 diverges when
the transverse ratio y and the reduced outer ratio L both diverge. -/
theorem bulk_trial_entropy {α : Type*} {l : Filter α} {y L : α → ℝ}
    {c d : ℝ} (hc : 0 < c) (hd : 2 < d)
    (hy : Tendsto y l atTop) (hL : Tendsto L l atTop) :
    Tendsto (fun n =>
      let g := bulkTrialScale d (y n) (L n)
      g * log (1 + c * y n / g^2) - (d-2) * log (1 + y n)) l atTop := by
  let g := fun n => bulkTrialScale d (y n) (L n)
  have hd₀ : 0 < d := by linarith
  have hγ : 0 < 1 - 1/d := sub_pos.mpr ((div_lt_one hd₀).mpr (by linarith))
  have h₁ : Tendsto (fun n => d * √(y n)) l atTop :=
    (Real.tendsto_sqrt_atTop.comp hy).const_mul_atTop hd₀
  have h₂ := hL.const_mul_atTop hγ
  have hg : Tendsto g l atTop := by
    refine tendsto_atTop.2 fun b => ?_
    filter_upwards [tendsto_atTop.1 h₁ b, tendsto_atTop.1 h₂ b] with n hn hm
    exact le_min hn hm
  apply bulk_entropy_tendsto (y:=y) (g:=g) hc (by positivity : 0 < 1/d^2) (sub_pos.mpr hd) hg
  filter_upwards [tendsto_atTop.1 hg 1, tendsto_atTop.1 hy 0] with n hn hm
  have hp : 0 < g n := lt_of_lt_of_le zero_lt_one hn
  have hs : (g n)^2 ≤ (d * √(y n))^2 :=
    pow_le_pow_left₀ hp.le (min_le_left _ _) 2
  rw [mul_pow,Real.sq_sqrt hm] at hs
  rw [div_le_div_iff₀ (sq_pos_of_pos hd₀) (sq_pos_of_pos hp), one_mul, mul_comm (y n)]
  exact hs

end FixedRank
