import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The scalar comparison in Sections 10 and 11 of fixed-unequal.tex.

Here q is the ratio of the absolute source increase to the positive target
increase, J is the one-copy mass J_*, v = 1/R and U is the transverse
volume. A single K ≥ 1 can absorb the finitely many constants in the
estimates. The input ratio bounds below are obtained in the draft by
dividing (13) by (11). The local laws giving those bounds are separate
obligations. -/

namespace FixedRank.Unequal
noncomputable section
open Real Filter
open scoped Topology

def decay (c U : ℝ) := U * exp (-c * U)

theorem decay_tendsto {c : ℝ} (hc : 0 < c) :
    Tendsto (decay c) atTop (𝓝 0) := by
  change Tendsto (fun U : ℝ => U * exp (-c * U)) atTop (𝓝 0)
  simpa only [Real.rpow_one] using
    tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero 1 c hc

theorem weighted_decay_tendsto {c : ℝ} (hc : 0 < c) :
    Tendsto (fun U => (1+U) * decay c U) atTop (𝓝 0) := by
  have h₂ : Tendsto (fun U : ℝ => U^2 * exp (-c * U)) atTop (𝓝 0) := by
    simpa only [Real.rpow_two] using
      tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero 2 c hc
  have h := (decay_tendsto hc).add h₂
  rw [zero_add] at h
  exact h.congr fun U => by unfold decay; ring

/-- The multiset factor is controlled even when the one-copy mass is large. -/
theorem exp_sub_one (x : ℝ) : exp x - 1 ≤ exp x * x := by
  have hh := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (-x)) (exp_pos x).le
  rw [← Real.exp_add, add_neg_cancel, Real.exp_zero] at hh
  linarith

/-- Bound the exponential using both endpoints of the affine exponent in h. -/
theorem endpoint {h v t J B : ℝ} (hh : 0 ≤ h) (hv : h ≤ v) (hj : 0 ≤ J)
    (h₀ : J ≤ B) (h₁ : exp (v*t) * J ≤ B) : exp (h*t) * J ≤ B := by
  rcases le_total 0 t with ht | ht
  · exact (mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr
      (mul_le_mul_of_nonneg_right hv ht)) hj).trans h₁
  · have he : exp (h*t) ≤ 1 := Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonneg_of_nonpos hh ht)
    exact (mul_le_of_le_one_left hj he).trans h₀

variable {K c U q σ v D J : ℝ}

private theorem small_mass {d y : ℝ}
    (hK : 1 ≤ K) (hU : 0 ≤ U) (hd : 0 < d) (hs : 0 ≤ σ)
    (hsv : σ*v ≤ K*(1+U)) (hj : 0 ≤ J) (hj₁ : J ≤ 2*K^2*decay c U)
    (hweighted : exp y * J ≤ 2*K^2*d*v*decay c U)
    (hratio : q*d ≤ K*σ * (exp y * (exp (K*J)-1)))
    (hsmall : 2*K^3*decay c U ≤ 1) :
    q ≤ 2*K^5*exp 1*((1+U)*decay c U) := by
  have hk : 0 < K := by linarith
  have hε : 0 ≤ decay c U := mul_nonneg hU (exp_pos _).le
  have hKJ : K*J ≤ 1 := calc
    _ ≤ K*(2*K^2*decay c U) := mul_le_mul_of_nonneg_left hj₁ hk.le
    _ = 2*K^3*decay c U := by ring
    _ ≤ 1 := hsmall
  have he : exp (K*J) - 1 ≤ exp 1 * (K*J) :=
    (exp_sub_one _).trans (mul_le_mul_of_nonneg_right
      (Real.exp_le_exp.mpr hKJ) (mul_nonneg hk.le hj))
  apply le_of_mul_le_mul_right _ hd
  calc
    _ ≤ K*σ * (exp y * (exp (K*J)-1)) := hratio
    _ ≤ K*σ * (exp y * (exp 1 * (K*J))) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left he (exp_pos _).le) (by positivity)
    _ = K^2*σ*exp 1 * (exp y * J) := by ring
    _ ≤ K^2*σ*exp 1 * (2*K^2*d*v*decay c U) :=
      mul_le_mul_of_nonneg_left hweighted (by positivity)
    _ = 2*K^4*exp 1*d*decay c U * (σ*v) := by ring
    _ ≤ 2*K^4*exp 1*d*decay c U * (K*(1+U)) :=
      mul_le_mul_of_nonneg_left hsv (by positivity)
    _ = _ := by ring

/-- The h ≥ 0 case. The two exponential hypotheses are the endpoint
estimates with t = a + 1 - μ₀ and x = -a*v. -/
theorem nonnegative_ratio {h t x : ℝ}
    (hK : 1 ≤ K) (hU : 0 ≤ U) (hd : 0 < D) (hs : 0 ≤ σ)
    (hsv : σ*v ≤ K*(1+U)) (hcap : D*v ≤ 1)
    (hh : 0 ≤ h) (hv : h ≤ v) (hj : 0 ≤ J)
    (hJ : J ≤ K*D*U*exp x)
    (h₀ : exp x ≤ K*v*exp (-c*U)) (h₁ : exp (x+v*t) ≤ K*v*exp (-c*U))
    (hratio : q*D ≤ K*σ * (exp (h*t) * (exp (K*J)-1)))
    (hsmall : 2*K^3*decay c U ≤ 1) :
    q ≤ 2*K^5*exp 1*((1+U)*decay c U) := by
  have hk : 0 < K := by linarith
  have hε : 0 ≤ decay c U := mul_nonneg hU (exp_pos _).le
  have hbase : J ≤ 2*K^2*D*v*decay c U := calc
    _ ≤ K*D*U*(K*v*exp (-c*U)) :=
      hJ.trans (mul_le_mul_of_nonneg_left h₀ (by positivity))
    _ ≤ 2*(K*D*U*(K*v*exp (-c*U))) := by
      have := hh.trans hv
      linarith [show 0 ≤ K*D*U*(K*v*exp (-c*U)) by positivity]
    _ = _ := by unfold decay; ring
  have hbound : J ≤ 2*K^2*decay c U := calc
    _ ≤ 2*K^2*D*v*decay c U := hbase
    _ = (2*K^2*decay c U)*(D*v) := by ring
    _ ≤ _ := mul_le_of_le_one_right (by positivity) hcap
  apply small_mass hK hU hd hs hsv hj hbound _ hratio hsmall
  apply endpoint hh hv hj hbase
  calc
    _ ≤ exp (v*t) * (K*D*U*exp x) := mul_le_mul_of_nonneg_left hJ (exp_pos _).le
    _ = K*D*U*exp (x+v*t) := by rw [Real.exp_add]; ring
    _ ≤ K*D*U*(K*v*exp (-c*U)) := mul_le_mul_of_nonneg_left h₁ (by positivity)
    _ ≤ 2*(K*D*U*(K*v*exp (-c*U))) := by
      have := hh.trans hv
      linarith [show 0 ≤ K*D*U*(K*v*exp (-c*U)) by positivity]
    _ = _ := by unfold decay; ring

/-- The case h < 0 and u = -h ≤ v, where D₁ is comparable to D. -/
theorem mild_ratio {u D₁ : ℝ}
    (hK : 1 ≤ K) (hU : 0 ≤ U) (hd : 0 < D) (hs : 0 ≤ σ)
    (hsv : σ*v ≤ K*(1+U)) (hcap : D*v ≤ 1)
    (hu : 0 ≤ u) (hv : u ≤ v) (hD : 0 < D₁) (hD₁ : D ≤ K*D₁)
    (hj : 0 ≤ J) (hJ : J ≤ K*D*(u+v)*decay c U)
    (hratio : q*D₁ ≤ K*σ * (exp (-u*D) * (exp (K*J)-1)))
    (hsmall : 2*K^3*decay c U ≤ 1) :
    q ≤ 2*K^5*exp 1*((1+U)*decay c U) := by
  have hk : 0 < K := by linarith
  have hv₀ := hu.trans hv
  have hε : 0 ≤ decay c U := mul_nonneg hU (exp_pos _).le
  have hbase : J ≤ 2*K*D*v*decay c U := calc
    _ ≤ K*D*(u+v)*decay c U := hJ
    _ ≤ K*D*(2*v)*decay c U := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left (by linarith) (by positivity)) hε
    _ = _ := by ring
  have hbound : J ≤ 2*K^2*decay c U := calc
    _ ≤ 2*K*D*v*decay c U := hbase
    _ = 2*K*decay c U*(D*v) := by ring
    _ ≤ 2*K*decay c U := mul_le_of_le_one_right (by positivity) hcap
    _ ≤ 2*K^2*decay c U := by
      have h := mul_le_mul_of_nonneg_left hK (show 0 ≤ 2*K*decay c U by positivity)
      linarith
  apply small_mass hK hU hD hs hsv hj hbound _ hratio hsmall
  calc
    _ ≤ J := mul_le_of_le_one_left hj
      (Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hu) hd.le))
    _ ≤ 2*K*D*v*decay c U := hbase
    _ = (2*K*v*decay c U)*D := by ring
    _ ≤ (2*K*v*decay c U)*(K*D₁) := mul_le_mul_of_nonneg_left hD₁ (by positivity)
    _ = _ := by ring

/-- The ratio bound in the strongly negative case is uniform in uD, even
when that quantity tends to infinity or oscillates. -/
theorem strong_ratio {u D₁ : ℝ}
    (hK : 1 ≤ K) (hU : 0 ≤ U) (hd : 0 < D)
    (hu : 0 < u) (hv : v ≤ u) (hD : 0 < D₁) (hD₁ : D ≤ K*(1+u*D)*D₁)
    (hJ : J ≤ K*D*(u+v)*decay c U)
    (hratio : q*(u*D₁) ≤ K * (exp (-u*D) * (exp (K*J)-1)))
    (hsmall : 2*K^2*decay c U ≤ 1/2) :
    q ≤ 4*K^4*decay c U := by
  have hk : 0 < K := by linarith
  have hε : 0 ≤ decay c U := mul_nonneg hU (exp_pos _).le
  have hbase : J ≤ 2*K*D*u*decay c U := calc
    _ ≤ K*D*(u+v)*decay c U := hJ
    _ ≤ K*D*(2*u)*decay c U := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left (by linarith) (by positivity)) hε
    _ = _ := by ring
  have hKJ : K*J ≤ u*D/2 := calc
    _ ≤ K*(2*K*D*u*decay c U) := mul_le_mul_of_nonneg_left hbase hk.le
    _ = (2*K^2*decay c U)*(u*D) := by ring
    _ ≤ 1/2*(u*D) := mul_le_mul_of_nonneg_right hsmall (by positivity)
    _ = _ := by ring
  have hdec : exp (-u*D + K*J) * (1+u*D) ≤ 2 := calc
    _ ≤ exp (-(u*D/2)) * (1+u*D) :=
      mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr (by linarith)) (by positivity)
    _ ≤ exp (-(u*D/2)) * (2 * exp (u*D/2)) :=
      mul_le_mul_of_nonneg_left (by linarith [Real.add_one_le_exp (u*D/2)]) (exp_pos _).le
    _ = 2 := by rw [mul_left_comm, ← Real.exp_add, neg_add_cancel, Real.exp_zero, mul_one]
  have hj' : J ≤ 2*K^2*u*D₁*decay c U*(1+u*D) := calc
    _ ≤ 2*K*D*u*decay c U := hbase
    _ = 2*K*u*decay c U * D := by ring
    _ ≤ 2*K*u*decay c U * (K*(1+u*D)*D₁) :=
      mul_le_mul_of_nonneg_left hD₁ (by positivity)
    _ = _ := by ring
  apply le_of_mul_le_mul_right _ (mul_pos hu hD)
  calc
    _ ≤ K * (exp (-u*D) * (exp (K*J)-1)) := hratio
    _ ≤ K * (exp (-u*D) * (exp (K*J)*(K*J))) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (exp_sub_one _) (exp_pos _).le) hk.le
    _ = K^2 * exp (-u*D+K*J) * J := by rw [Real.exp_add]; ring
    _ ≤ K^2 * exp (-u*D+K*J) * (2*K^2*u*D₁*decay c U*(1+u*D)) :=
      mul_le_mul_of_nonneg_left hj' (by positivity)
    _ = 2*K^4*decay c U*(u*D₁) * (exp (-u*D+K*J) * (1+u*D)) := by ring
    _ ≤ 2*K^4*decay c U*(u*D₁) * 2 := mul_le_mul_of_nonneg_left hdec (by positivity)
    _ = _ := by ring

/-- The parameter bounds may come from different regimes at different n.
Each constructor gives the scalar inputs before the small-mass cutoff. -/
inductive RatioInputs (K c U q : ℝ) : Prop where
  | nonnegative (σ v D J h t x : ℝ) (hd : 0 < D) (hs : 0 ≤ σ)
      (hsv : σ*v ≤ K*(1+U)) (hcap : D*v ≤ 1)
      (hh : 0 ≤ h) (hv : h ≤ v) (hj : 0 ≤ J)
      (hJ : J ≤ K*D*U*exp x)
      (h₀ : exp x ≤ K*v*exp (-c*U)) (h₁ : exp (x+v*t) ≤ K*v*exp (-c*U))
      (hratio : q*D ≤ K*σ * (exp (h*t) * (exp (K*J)-1)))
  | mild (σ v D J u D₁ : ℝ) (hd : 0 < D) (hs : 0 ≤ σ)
      (hsv : σ*v ≤ K*(1+U)) (hcap : D*v ≤ 1)
      (hu : 0 ≤ u) (hv : u ≤ v) (hD : 0 < D₁) (hD₁ : D ≤ K*D₁)
      (hj : 0 ≤ J) (hJ : J ≤ K*D*(u+v)*decay c U)
      (hratio : q*D₁ ≤ K*σ * (exp (-u*D) * (exp (K*J)-1)))
  | strong (v D J u D₁ : ℝ) (hd : 0 < D)
      (hu : 0 < u) (hv : v ≤ u) (hD : 0 < D₁) (hD₁ : D ≤ K*(1+u*D)*D₁)
      (hJ : J ≤ K*D*(u+v)*decay c U)
      (hratio : q*(u*D₁) ≤ K * (exp (-u*D) * (exp (K*J)-1)))

theorem ratio_bound (hK : 1 ≤ K) (hU : 0 ≤ U)
    (hsmall : 2*K^3*decay c U ≤ 1) (hsmall' : 2*K^2*decay c U ≤ 1/2)
    (h : RatioInputs K c U q) :
    q ≤ 2*K^5*exp 1*((1+U)*decay c U) + 4*K^4*decay c U := by
  have hk : 0 < K := by linarith
  have hε : 0 ≤ decay c U := mul_nonneg hU (exp_pos _).le
  cases h with
  | nonnegative σ v D J h t x hd hs hsv hcap hh hv hj hJ h₀ h₁ hratio =>
    exact le_add_of_le_of_nonneg (nonnegative_ratio hK hU hd hs hsv hcap hh hv hj hJ h₀ h₁
      hratio hsmall) (by positivity)
  | mild σ v D J u D₁ hd hs hsv hcap hu hv hD hD₁ hj hJ hratio =>
    exact le_add_of_le_of_nonneg (mild_ratio hK hU hd hs hsv hcap hu hv hD hD₁ hj hJ hratio
      hsmall) (by positivity)
  | strong v D J u D₁ hd hu hv hD hD₁ hJ hratio =>
    exact le_add_of_nonneg_of_le (by positivity) (strong_ratio hK hU hd hu hv hD hD₁ hJ hratio
      hsmall')

/-- Only U must diverge. No limiting behavior is imposed on the choice
of branch, the count parameters, or uD. -/
theorem ratio_tendsto {U q : ℕ → ℝ} (hK : 1 ≤ K) (hc : 0 < c)
    (hU : Tendsto U atTop atTop)
    (h : ∀ᶠ n in atTop, 0 ≤ q n ∧ RatioInputs K c (U n) (q n)) :
    Tendsto q atTop (𝓝 0) := by
  have he : Tendsto (fun n => decay c (U n)) atTop (𝓝 0) := (decay_tendsto hc).comp hU
  have hw : Tendsto (fun n => (1+U n) * decay c (U n)) atTop (𝓝 0) :=
    (weighted_decay_tendsto hc).comp hU
  have he' (A : ℝ) : Tendsto (fun n => A * decay c (U n)) atTop (𝓝 0) := by
    simpa only [mul_zero] using he.const_mul A
  have hw' : Tendsto (fun n => 2*K^5*exp 1*((1+U n)*decay c (U n)) + 4*K^4*decay c (U n))
      atTop (𝓝 0) := by
    simpa only [mul_zero, zero_add] using (hw.const_mul (2*K^5*exp 1)).add (he' (4*K^4))
  refine squeeze_zero' (h.mono fun _ hn => hn.1) ?_ hw'
  filter_upwards [h, hU.eventually (eventually_ge_atTop 0),
    (he' (2*K^3)).eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1)),
    (he' (2*K^2)).eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/2))]
    with n hn hu h₁ h₂
  exact ratio_bound hK hu (le_of_lt h₁) (le_of_lt h₂) hn.2

/-- Recover strict comparison of the original increments from the ratio. -/
theorem eventually_strict {U source target : ℕ → ℝ} (hK : 1 ≤ K) (hc : 0 < c)
    (hU : Tendsto U atTop atTop)
    (h : ∀ᶠ n in atTop, 0 < target n ∧ RatioInputs K c (U n) (|source n| / target n)) :
    ∀ᶠ n in atTop, source n < target n := by
  have hlim : Tendsto (fun n => |source n| / target n) atTop (𝓝 0) :=
    ratio_tendsto hK hc hU (h.mono fun n hn => ⟨div_nonneg (abs_nonneg _) hn.1.le,hn.2⟩)
  filter_upwards [h, hlim.eventually (gt_mem_nhds zero_lt_one)] with n hn ht
  exact lt_of_le_of_lt (le_abs_self _) ((div_lt_one hn.1).mp ht)

end
end FixedRank.Unequal
