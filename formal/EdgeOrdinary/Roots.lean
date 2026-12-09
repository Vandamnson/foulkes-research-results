import EdgeTransfer.Transverse

/-! Split off the first root at the ordinary saddle. -/
namespace FixedRank.EdgeOrdinary
open Conditioned EdgeTransfer Coupling EdgeWall
noncomputable section

def base (q t : ℝ) := (1-q)*(1-t)*(1-t/q)
def roots (q t y w : ℝ) : ℂ :=
  (1-(q:ℂ)*wave y)*(1-(t:ℂ)*wave w)*(1-((t/q:ℝ):ℂ)*wave (w-y))

theorem weyl (x φ : Fin 3 → ℝ) (hx0 : x 0 = 1) (hφ : φ 0 = 0) :
    weylFactor x φ = roots (x 1) (x 2) (φ 1) (φ 2) := by
  rw [weyl_eq x φ hx0 hφ,roots,Complex.ofReal_div,mul_div_mul_comm]
  rw [wave,wave,wave,← Complex.exp_sub]
  push_cast
  rw [mul_sub Complex.I]

theorem roots_estimate {q t : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 ≤ t)
    (htq : t ≤ q) (y w : ℝ) :
    ‖roots q t y w - (base q t:ℂ)‖ ≤ 4*|y|+4*(1-q)*(|y|+|w|) ∧
    ‖roots q t y w‖ ≤ 4*((1-q)+|y|) := by
  let U (a u : ℝ) := 1-(a:ℂ)*wave u
  have h0 (r : ℝ) (hr : r ≤ 1) : ‖(1-r:ℂ)‖ = 1-r := by
    rw [← Complex.ofReal_one,← Complex.ofReal_sub,Complex.norm_real,Real.norm_eq_abs,
      abs_of_nonneg (sub_nonneg.mpr hr)]
  have hm := root_bound hq.le hq1 y
  have hn := root_bound ht (htq.trans hq1) w
  have hp := root_bound (div_nonneg ht hq.le) ((div_le_one hq).mpr htq) (w-y)
  have huv : ‖U t w * U (t/q) (w-y)‖ ≤ 4 := by
    rw [norm_mul]
    exact (mul_le_mul hn.1 hp.1 (norm_nonneg _) (by norm_num)).trans (by norm_num)
  have hdiff : ‖U t w * U (t/q) (w-y) - (1-t:ℂ)*(1-((t/q:ℝ):ℂ))‖ ≤
      4*(|y|+|w|) := by
    have he (a b r s : ℂ) : a*b-r*s = (a-r)*b+r*(b-s) := by ring
    rw [he]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul,norm_mul,h0 _ (htq.trans hq1)]
    refine (add_le_add (mul_le_mul hn.2 hp.1 (norm_nonneg _) (abs_nonneg _))
      (mul_le_mul (sub_le_self _ ht) hp.2 (norm_nonneg _) zero_le_one)).trans ?_
    linarith [abs_sub w y,abs_nonneg y,abs_nonneg w]
  have hq0 := sub_nonneg.mpr hq1
  change ‖U q y * U t w * U (t/q) (w-y) - (base q t:ℂ)‖ ≤ _ ∧
    ‖U q y * U t w * U (t/q) (w-y)‖ ≤ _
  rw [mul_assoc (U q y)]
  constructor
  · have he (a b r s : ℂ) : a*b-r*s = (a-r)*b+r*(b-s) := by ring
    rw [base,mul_assoc (1-q),Complex.ofReal_mul,Complex.ofReal_mul,Complex.ofReal_sub,
      Complex.ofReal_sub,Complex.ofReal_sub,Complex.ofReal_one,he]
    refine (norm_add_le _ _).trans ?_
    rw [norm_mul,norm_mul (1-q:ℂ),h0 _ hq1]
    refine (add_le_add (mul_le_mul hm.2 huv (norm_nonneg _) (abs_nonneg _))
      (mul_le_mul_of_nonneg_left hdiff hq0)).trans_eq ?_
    ring
  · have hb : ‖U q y‖ ≤ 1-q+|y| := by
      have hh := norm_le_norm_sub_add (U q y) (1-q:ℂ)
      rw [h0 _ hq1] at hh
      exact hh.trans ((add_le_add hm.2 le_rfl).trans_eq (add_comm _ _))
    rw [norm_mul,mul_comm 4]
    exact mul_le_mul hb huv (norm_nonneg _) (by positivity)

end
end FixedRank.EdgeOrdinary
