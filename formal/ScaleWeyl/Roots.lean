import ScaleWeyl.Pair
import ScaleBox.Profile
import MovingScale.Gap
import EdgeOrdinary.Roots

namespace FixedRank.ScaleWeyl
open Tilt ScaleBox Conditioned EdgeTransfer
noncomputable section

def factor (q t y w : ℝ) : ℂ :=
  (1-(t:ℂ)*wave w)*(1-((t/q:ℝ):ℂ)*wave (w-y))

def base (q t : ℝ) := (1-t)*(1-t/q)

theorem margin {q t J κ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1)
    (htq : t ≤ q) (hJ : 0 < J) (hk : κ ≤ (q-t)*J) :
    κ ≤ (1-t)*J ∧ κ ≤ (1-t/q)*J := by
  have h : q-t ≤ 1-t/q := by
    rw [le_sub_comm,div_le_iff₀ hq]
    linarith only [mul_nonneg (sub_nonneg.mpr hq1) (sub_nonneg.mpr htq)]
  exact ⟨hk.trans (mul_le_mul_of_nonneg_right (by linarith only [hq1]) hJ.le),
    hk.trans (mul_le_mul_of_nonneg_right h hJ.le)⟩

theorem relative {q t J κ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 ≤ t)
    (htq : t ≤ q) (hJ : 0 < J) (hk : 0 < κ) (hsep : κ ≤ (q-t)*J)
    (y w : ℝ) :
    let d := J*(|y|+|w|)/κ
    ‖factor q t y w - (base q t:ℂ)‖ ≤ base q t*(d*(2+d)) ∧
    ‖factor q t y w‖ ≤ base q t*(1+d)^2 := by
  obtain ⟨h1,h2⟩ := margin hq hq1 htq hJ hsep
  have h3 := (div_le_one hq).mpr htq
  have hr {p v : ℝ} (hp : 0 ≤ p) (hp1 : p ≤ 1) (hm : κ ≤ (1-p)*J)
      (hv : |v| ≤ |y|+|w|) :
      ‖1-(p:ℂ)*wave v - ((1-p:ℝ):ℂ)‖ ≤ (1-p)*(J*(|y|+|w|)/κ) := by
    rw [Complex.ofReal_sub,Complex.ofReal_one]
    refine ((root_bound hp hp1 v).2.trans hv).trans ?_
    rw [← mul_div_assoc,le_div_iff₀ hk]
    linarith only [mul_le_mul_of_nonneg_right hm (add_nonneg (abs_nonneg y) (abs_nonneg w))]
  exact pair_relative (sub_nonneg.mpr (htq.trans hq1)) (sub_nonneg.mpr h3) (by positivity)
    (hr ht (htq.trans hq1) h1 (le_add_of_nonneg_left (abs_nonneg y)))
    (hr (div_nonneg ht hq.le) h3 h2 ((abs_sub w y).trans_eq (add_comm _ _)))

end
end FixedRank.ScaleWeyl
