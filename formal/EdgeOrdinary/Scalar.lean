import EdgeError.Interpolation

/-! Perturb the three factors without paying the reciprocal of a
small root in the Gaussian approximation. -/
namespace FixedRank.EdgeOrdinary
open EdgeError

theorem product {J W M : ℂ} {G B m R E P η K : ℝ}
    (hr : 0 ≤ R) (he : 0 ≤ E) (he1 : E ≤ 1) (hp : 1 ≤ P) (hη : 0 < η) (hk : 0 ≤ K)
    (hb : |B| ≤ R) (hj : ‖J‖ ≤ E^2) (hg : |G| ≤ E^2) (hm : ‖M‖ ≤ 1)
    (hjg : ‖J-(G:ℂ)‖ ≤ η*P^3*E)
    (hw : ‖W-(B:ℂ)‖ ≤ 24*η*R*P) (hmm : ‖M-(m:ℂ)‖ ≤ 6*K*η*P) :
    ‖J*W*M-((G*B*m:ℝ):ℂ)‖ ≤ (25+6*K)*η*R*P^3*E := by
  have hp0 := zero_lt_one.trans_le hp
  have he2 : E^2 ≤ E := by rw [sq]; exact mul_le_of_le_one_right he he1
  have hp3 := le_self_pow₀ hp (by decide : 3 ≠ 0)
  have hid : J*W*M-((G*B*m:ℝ):ℂ) =
    J*(W-B)*M+(J-G)*(B:ℂ)*M+(G:ℂ)*(B:ℂ)*(M-m) := by push_cast; ring
  have hw' := hw.trans (mul_le_mul_of_nonneg_left hp3 (by positivity))
  have hm' := hmm.trans (mul_le_mul_of_nonneg_left hp3 (by positivity))
  rw [hid]
  refine (norm_add_le _ _).trans ((add_le_add (norm_add_le _ _) le_rfl).trans ?_)
  simp only [norm_mul,Complex.norm_real,Real.norm_eq_abs]
  have h1 := mul_le_mul (mul_le_mul (hj.trans he2) hw' (norm_nonneg _) he)
    hm (norm_nonneg _) (by positivity)
  have h2 := mul_le_mul (mul_le_mul hjg hb (abs_nonneg _) (by positivity))
    hm (norm_nonneg _) (by positivity)
  have h3 := mul_le_mul (mul_le_mul (hg.trans he2) hb (abs_nonneg _) he)
    hm' (norm_nonneg _) (by positivity)
  exact (add_le_add (add_le_add h1 h2) h3).trans_eq (by ring)

theorem approx {a C d P E η U : ℝ} (ha : 1 ≤ a) (hC : 0 < C) (hd : 0 ≤ d)
    (hp : 1 ≤ P) (he : 0 ≤ E) (hη : 0 < η) (hu : 0 ≤ U)
    (hs : Real.sqrt a*d ≤ 3*P) (hc : U ≤ C*(a+1)*d^3) (hg : U ≤ 2*E^2)
    (hsave : 4*(54*C) ≤ η^2*Real.sqrt a) : U ≤ η*P^3*E := by
  have ha0 := zero_lt_one.trans_le ha
  have hp0 := zero_lt_one.trans_le hp
  have hcent : U*Real.sqrt a ≤ 54*C*1*P^4 := by
    calc
      _ ≤ C*(2*a)*d^3*Real.sqrt a := by
        refine (mul_le_mul_of_nonneg_right hc (Real.sqrt_nonneg a)).trans ?_
        gcongr
        linarith
      _ = 2*C*(Real.sqrt a*d)^3 := by
        rw [mul_pow,pow_succ (Real.sqrt a) 2,Real.sq_sqrt ha0.le]
        ring
      _ ≤ 2*C*(3*P)^3 := by gcongr
      _ = 54*C*1*P^3 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hp (by decide : 3 ≤ 4)) (by positivity)
  have hglob : U ≤ 4*1*P*E^2 :=
    hg.trans (mul_le_mul_of_nonneg_right (by linarith) (sq_nonneg E))
  simpa only [mul_one] using combine hu hp zero_le_one he (Real.sqrt_pos.mpr ha0)
    (by positivity) hη hcent hglob hsave

end FixedRank.EdgeOrdinary
