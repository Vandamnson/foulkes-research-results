import EdgeOrdinary.Bound
import TiltIntegral.Lower

/-! A Gaussian lower bound with a separate scale for each variable. -/
namespace FixedRank.EdgeOrdinary
open Finset Extraction Proxy EdgeNormal
noncomputable section

theorem lower_product {r : ℕ} {s : Fin r → ℝ} (hs : ∀ i, 1 ≤ s i)
    (E : (Fin r → ℝ) → ℝ) (he : Continuous E)
    (hb : ∀ θ, E θ ≤ ∑ i, (s i * θ i)^2) :
    (Real.exp (-1) / Real.pi)^r ≤
      (average r (fun θ => (Real.exp (-E θ) : ℂ))).re * ∏ i, s i := by
  let f := fun i (t : ℝ) => Real.exp (-(s i*t)^2)
  have hf (i) : Continuous (f i) := by unfold f; fun_prop
  have hp := average_majorant (fun θ : Fin r → ℝ => ∏ i, (f i (θ i) : ℂ))
    (fun θ => Real.exp (-E θ)) he.neg.rexp (by
      intro θ _
      rw [← Complex.ofReal_prod,Complex.norm_of_nonneg
        (prod_nonneg fun _ _ => (Real.exp_pos _).le)]
      rw [← Real.exp_sum,sum_neg_distrib]
      exact Real.exp_le_exp.mpr (neg_le_neg (hb θ)))
  rw [average_prod_separated (fun i : Fin r => fun t => (f i t:ℂ))
    (fun i => Complex.continuous_ofReal.comp (hf i)),norm_prod] at hp
  have hi (i : Fin r) :
      Real.exp (-1)/Real.pi ≤ ‖mean (fun t => (f i t:ℂ))‖ * s i := by
    rw [mean_ofReal,Complex.norm_real,Real.norm_eq_abs]
    exact (TiltIntegral.interval_lower (hs i)).trans
      (mul_le_mul_of_nonneg_right (le_abs_self _) (zero_le_one.trans (hs i)))
  have hh := prod_le_prod₀ (s:=univ) (fun i _ =>
    show 0 ≤ Real.exp (-1)/Real.pi by positivity) (fun i _ => hi i)
  rw [prod_const,card_univ,Fintype.card_fin,prod_mul_distrib] at hh
  exact hh.trans (mul_le_mul_of_nonneg_right hp
    (prod_nonneg fun i _ => zero_le_one.trans (hs i)))

theorem mass_lower {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ B : ℝ, 0 < B ∧ ∀ a : ℕ, 1 ≤ a → ∀ z q t : ℝ, 0 < z → z ≤ ρ →
      0 < q → q ≤ 1 → 0 ≤ t → t ≤ ρ →
      B ≤ (average 3 (fun ψ => (realPart a z q t ψ:ℂ))).re * ((a:ℝ)^2*Real.sqrt a) := by
  obtain ⟨K,hK,h⟩ := EdgeWall.upper hr hr1
  let U := 1+3*K
  have hU : 1 ≤ U := by unfold U; linarith
  have hu0 := zero_lt_one.trans_le hU
  refine ⟨(Real.exp (-1)/Real.pi)^3/U^3,by positivity,?_⟩
  intro a ha z q t hz hzr hq hq1 ht htr
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hs : 1 ≤ Real.sqrt a := by simpa using Real.sqrt_le_sqrt ha1
  let s : Fin 3 → ℝ := ![U*Real.sqrt a,U*a*Real.sqrt a,U*Real.sqrt a]
  have hs' (i : Fin 3) : 1 ≤ s i := by
    fin_cases i
    · exact one_le_mul_of_one_le_of_one_le hU hs
    · exact one_le_mul_of_one_le_of_one_le (one_le_mul_of_one_le_of_one_le hU ha1) hs
    · exact one_le_mul_of_one_le_of_one_le hU hs
  let E := fun ψ : Fin 3 → ℝ => quad a z q t (ψ 0) (ψ 1) (ψ 2)/2
  have he : Continuous E := by unfold E quad CompactEdge.tri angle; fun_prop
  have hb (ψ) : E ψ ≤ ∑ i, (s i * ψ i)^2 := by
    let x := ψ 0
    let y := (a:ℝ)*ψ 1
    let w := ψ 2
    have hd : distance a x (ψ 1) w ^2 ≤ 3*(x^2+y^2+w^2) := by
      have hxy : (a:ℝ)*|ψ 1| = |y| := by unfold y; rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg a : (0:ℝ) ≤ a)]
      rw [distance,hxy]
      linarith only [sq_nonneg (|x|-|y|),sq_nonneg (|x|-|w|),sq_nonneg (|y|-|w|),sq_abs x,sq_abs y,sq_abs w]
    have hU2 : 3*K ≤ U^2 := by nlinarith [show U = 1+3*K from rfl]
    refine (div_le_div_of_nonneg_right (h a z q t x (ψ 1) w hz hzr hq hq1 ht htr)
      (by norm_num : (0:ℝ) ≤ 2)).trans ?_
    calc
      _ ≤ 2*(a:ℝ)*K*(3*(x^2+y^2+w^2))/2 :=
        div_le_div_of_nonneg_right (mul_le_mul (mul_le_mul_of_nonneg_right
          (by linarith) hK.le) hd (sq_nonneg _) (by positivity)) (by norm_num)
      _ = 3*K*((a:ℝ)*(x^2+y^2+w^2)) := by ring
      _ ≤ U^2*((a:ℝ)*(x^2+y^2+w^2)) := mul_le_mul_of_nonneg_right hU2 (by positivity)
      _ = _ := by
        rw [Fin.sum_univ_three]
        change _ = (U*Real.sqrt a*ψ 0)^2+(U*a*Real.sqrt a*ψ 1)^2+(U*Real.sqrt a*ψ 2)^2
        unfold x y w
        simp only [mul_pow,Real.sq_sqrt (Nat.cast_nonneg a)]
        ring
  have hh := lower_product hs' E he hb
  have hp : ∏ i, s i = (a:ℝ)^2*Real.sqrt a*U^3 := by
    rw [Fin.prod_univ_three]
    change U*Real.sqrt a*(U*a*Real.sqrt a)*(U*Real.sqrt a) = _
    ring_nf
    rw [show (Real.sqrt a)^3 = (Real.sqrt a)^2*Real.sqrt a by ring,Real.sq_sqrt (Nat.cast_nonneg a)]
    ring
  rw [hp,← mul_assoc] at hh
  unfold E at hh
  simp only [← neg_div] at hh
  exact (div_le_iff₀ (by positivity : 0 < U^3)).mpr hh

end
end FixedRank.EdgeOrdinary
