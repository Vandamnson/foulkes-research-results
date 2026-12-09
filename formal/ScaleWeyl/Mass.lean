import EdgeOrdinary.Mass
import ScaleBox.Upper

namespace FixedRank.ScaleWeyl
open Tilt EdgeNormal EdgeOrdinary Extraction Finset
noncomputable section

theorem mass_lower {L : ℝ} (hL : 0 < L) :
    ∃ B : ℝ, 0 < B ∧ ∀ a : ℕ, 1 ≤ a → ∀ z q t : ℝ, 0 < z → z ≤ 1/2 →
      0 < q → q ≤ 1 → 0 < t → t ≤ 1 → 1 ≤ br t (a+1) → z*br t (a+1) ≤ L →
      B ≤ (average 3 (fun ψ => (EdgeOrdinary.realPart a z q t ψ:ℂ))).re *
        ((a:ℝ)^2*Real.sqrt a*br t (a+1)) := by
  let K := 12336*L
  have hK : 0 < K := by unfold K; positivity
  let U := 1+3*K
  have hU : 1 ≤ U := by unfold U; linarith
  have hu0 := zero_lt_one.trans_le hU
  refine ⟨(Real.exp (-1)/Real.pi)^3/U^3,by positivity,?_⟩
  intro a ha z q t hz hz2 hq hq1 ht ht1 hJ hk
  let J := br t (a+1)
  have hj : 0 < J := zero_lt_one.trans_le hJ
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hs : 1 ≤ Real.sqrt a := by simpa using Real.sqrt_le_sqrt ha1
  let s : Fin 3 → ℝ := ![U*Real.sqrt a,U*a*Real.sqrt a,U*J*Real.sqrt a]
  have hs' (i : Fin 3) : 1 ≤ s i := by
    fin_cases i
    · exact one_le_mul_of_one_le_of_one_le hU hs
    · exact one_le_mul_of_one_le_of_one_le (one_le_mul_of_one_le_of_one_le hU ha1) hs
    · exact one_le_mul_of_one_le_of_one_le (one_le_mul_of_one_le_of_one_le hU hJ) hs
  let E := fun ψ : Fin 3 → ℝ => quad a z q t (ψ 0) (ψ 1) (ψ 2)/2
  have he : Continuous E := by unfold E quad CompactEdge.tri angle; fun_prop
  have hb (ψ) : E ψ ≤ ∑ i, (s i * ψ i)^2 := by
    let x := ψ 0
    let y := (a:ℝ)*ψ 1
    let w := J*ψ 2
    have hd : ScaleBox.span a J x (ψ 1) (ψ 2) ^2 ≤ 3*(x^2+y^2+w^2) := by
      have hxy : (a:ℝ)*|ψ 1| = |y| := by unfold y; rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg a : (0:ℝ) ≤ a)]
      have hw : J*|ψ 2| = |w| := by unfold w; rw [abs_mul,abs_of_pos hj]
      rw [ScaleBox.span,hxy,hw]
      linarith only [sq_nonneg (|x|-|y|),sq_nonneg (|x|-|w|),sq_nonneg (|y|-|w|),sq_abs x,sq_abs y,sq_abs w]
    have hU2 : 3*K ≤ U^2 := by nlinarith [show U = 1+3*K from rfl]
    refine (div_le_div_of_nonneg_right (ScaleBox.upper ha hz hz2 hq hq1 ht ht1 hJ hk x (ψ 1) (ψ 2))
      (by norm_num : (0:ℝ) ≤ 2)).trans ?_
    calc
      _ ≤ 2*(a:ℝ)*K*(3*(x^2+y^2+w^2))/2 :=
        div_le_div_of_nonneg_right (mul_le_mul (mul_le_mul_of_nonneg_right
          (by linarith) hK.le) hd (sq_nonneg _) (by positivity)) (by norm_num)
      _ = 3*K*((a:ℝ)*(x^2+y^2+w^2)) := by ring
      _ ≤ U^2*((a:ℝ)*(x^2+y^2+w^2)) := mul_le_mul_of_nonneg_right hU2 (by positivity)
      _ = _ := by
        rw [Fin.sum_univ_three]
        change _ = (U*Real.sqrt a*ψ 0)^2+(U*a*Real.sqrt a*ψ 1)^2+(U*J*Real.sqrt a*ψ 2)^2
        unfold x y w
        simp only [mul_pow,Real.sq_sqrt (Nat.cast_nonneg a)]
        ring
  have hh := lower_product hs' E he hb
  have hp : ∏ i, s i = (a:ℝ)^2*Real.sqrt a*J*U^3 := by
    rw [Fin.prod_univ_three]
    change U*Real.sqrt a*(U*a*Real.sqrt a)*(U*J*Real.sqrt a) = _
    ring_nf
    rw [show (Real.sqrt a)^3 = (Real.sqrt a)^2*Real.sqrt a by ring,Real.sq_sqrt (Nat.cast_nonneg a)]
    ring
  rw [hp,← mul_assoc] at hh
  unfold E at hh
  simp only [← neg_div] at hh
  exact (div_le_iff₀ (by positivity : 0 < U^3)).mpr hh

end
end FixedRank.ScaleWeyl
