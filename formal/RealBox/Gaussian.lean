import EdgeError.Box
import EdgeWall.Quadratic
import RealBox.Cube
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-! The exact mass of the product Gaussian in the three angular scales. -/
namespace FixedRank.RealBox
open MeasureTheory
noncomputable section

def energy (a : ℝ) (p : Space) := a*(p.2.2^2+(a*p.1)^2+p.2.1^2)
def gaussian (a c : ℝ) (p : Space) := Real.exp (-c*energy a p)
def line (c s x : ℝ) := Real.exp (-c*(s*x)^2)
def constant (c : ℝ) := Real.sqrt (Real.pi/c)^3

theorem line_integrable {c s : ℝ} (hc : 0 < c) (hs : 0 < s) : Integrable (line c s) :=
  (integrable_comp_mul_left_iff (fun u => Real.exp (-c*u^2)) hs.ne').mpr
    (integrable_exp_neg_mul_sq hc)

theorem line_integral (c : ℝ) {s : ℝ} (hs : 0 < s) :
    (∫ x : ℝ, line c s x) = s⁻¹ * Real.sqrt (Real.pi/c) := by
  unfold line
  rw [Measure.integral_comp_mul_left (fun x => Real.exp (-c*x^2)) s,integral_gaussian,
    abs_of_pos (inv_pos.mpr hs),smul_eq_mul]

theorem factor {a : ℝ} (ha : 0 < a) (c : ℝ) (p : Space) :
    gaussian a c p = line c (a*Real.sqrt a) p.1 *
      (line c (Real.sqrt a) p.2.1 * line c (Real.sqrt a) p.2.2) := by
  unfold gaussian energy line
  rw [← Real.exp_add,← Real.exp_add]
  apply congrArg Real.exp
  simp only [mul_pow,Real.sq_sqrt ha.le]
  ring

theorem gaussian_integrable {a c : ℝ} (ha : 0 < a) (hc : 0 < c) :
    Integrable (gaussian a c) := by
  have h := line_integrable hc (Real.sqrt_pos.mpr ha)
  have he : gaussian a c = fun p : Space => line c (a*Real.sqrt a) p.1 *
      (line c (Real.sqrt a) p.2.1 * line c (Real.sqrt a) p.2.2) := funext (factor ha c)
  rw [he]
  exact (line_integrable hc (mul_pos ha (Real.sqrt_pos.mpr ha))).mul_prod (h.mul_prod h)

theorem gaussian_integral {a : ℝ} (ha : 0 < a) (c : ℝ) :
    (∫ p, gaussian a c p) = constant c/(a^2*Real.sqrt a) := by
  have hs := Real.sqrt_pos.mpr ha
  simp_rw [factor ha c]
  rw [Measure.volume_eq_prod,integral_prod_mul (line c (a*Real.sqrt a))
    (fun p : ℝ × ℝ => line c (Real.sqrt a) p.1 * line c (Real.sqrt a) p.2),
    Measure.volume_eq_prod,integral_prod_mul,line_integral _ (mul_pos ha hs),line_integral _ hs]
  unfold constant
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha.le,mul_comm]

end
end FixedRank.RealBox


/-! Elementary comparisons with the scaled product Gaussian. -/
namespace FixedRank.RealBox
open EdgeNormal
noncomputable section

theorem energy_nonneg {a : ℝ} (ha : 0 ≤ a) (p : Space) : 0 ≤ energy a p := by
  unfold energy
  positivity

theorem middle_le {a : ℝ} (ha : 0 ≤ a) (p : Space) :
    a^3*p.1^2 ≤ energy a p := by
  unfold energy
  rw [show a^3*p.1^2 = a*(a*p.1)^2 by ring]
  exact mul_le_mul_of_nonneg_left ((le_add_of_nonneg_left (sq_nonneg _)).trans
    (le_add_of_nonneg_right (sq_nonneg _))) ha

theorem outside_energy {a : ℝ} (ha : 1 ≤ a) {p : Space} (hp : p ∉ cube) :
    a ≤ energy a p := by
  have ha0 := zero_le_one.trans ha
  have hs (x : ℝ) (hx : x ∉ band) : 1 ≤ x^2 := by
    have hx' : 1 ≤ |x| := by
      simp only [band,Set.mem_Ioc,not_and_or,not_lt,not_le] at hx
      rcases hx with h | h
      · linarith [neg_le_abs x, Real.pi_gt_three]
      · linarith [le_abs_self x, Real.pi_gt_three]
    simpa only [sq_abs] using one_le_pow₀ hx' (n:=2)
  refine le_mul_of_one_le_right ha0 ?_
  simp only [cube,Set.mem_prod,not_and_or] at hp
  rcases hp with h|h|h
  · have hey := one_le_mul_of_one_le_of_one_le (one_le_pow₀ ha (n:=2)) (hs _ h)
    rw [mul_pow]
    linarith only [hey,sq_nonneg p.2.1,sq_nonneg p.2.2]
  · linarith only [hs _ h,sq_nonneg (a*p.1),sq_nonneg p.2.2]
  · linarith only [hs _ h,sq_nonneg (a*p.1),sq_nonneg p.2.1]

theorem upper {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ K : ℝ, 0 < K ∧ ∀ a : ℕ, 1 ≤ a → ∀ z t : ℝ, 0 < z → z ≤ ρ → 0 ≤ t → t ≤ ρ →
    ∀ p : Space, quad a z 1 t p.2.2 p.1 p.2.1 /2 ≤ K*energy a p := by
  obtain ⟨K,hK,h⟩ := EdgeWall.upper hr hr1
  refine ⟨3*K,by positivity,?_⟩
  intro a ha z t hz hzr ht htr p
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have hd (u y w : ℝ) :
      (|u|+(a:ℝ)*|y|+|w|)^2 ≤ 3*(u^2+((a:ℝ)*y)^2+w^2) := by
    have h0 := sq_nonneg (|u|-|(a:ℝ)*y|)
    have h1 := sq_nonneg (|u|-|w|)
    have h2 := sq_nonneg (|(a:ℝ)*y|-|w|)
    rw [show (a:ℝ)*|y| = |(a:ℝ)*y| by rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg a : (0:ℝ) ≤ a)]]
    linarith only [h0,h1,h2,sq_abs u,sq_abs ((a:ℝ)*y),sq_abs w]
  refine (div_le_div_of_nonneg_right
    (h a z 1 t p.2.2 p.1 p.2.1 hz hzr zero_lt_one le_rfl ht htr)
    (by norm_num : (0:ℝ) ≤ 2)).trans ?_
  calc
    _ ≤ 2*(a:ℝ)*K*(3*(p.2.2^2+((a:ℝ)*p.1)^2+p.2.1^2))/2 :=
      div_le_div_of_nonneg_right (mul_le_mul
        (mul_le_mul_of_nonneg_right (by linarith) hK.le)
        (hd _ _ _) (sq_nonneg _) (by positivity)) (by norm_num)
    _ = _ := by unfold energy; ring

end
end FixedRank.RealBox


/-! Domination on all of real space and the additional degree saving
outside the principal cube. -/
namespace FixedRank.RealBox
open EdgeNormal EdgeError MeasureTheory
noncomputable section

def signed (a : ℕ) (z t L : ℝ) (p : Space) := density a z t L p.1 p.2.1 p.2.2
def unsigned (a : ℕ) (z t : ℝ) (p : Space) :=
  Real.exp (-quad a z 1 t p.2.2 p.1 p.2.1/2)

theorem absorb {c X : ℝ} (hc : 0 < c) (hx : 0 ≤ X) :
    (1+X)^2 * Real.exp (-(3*c)*X) ≤ (1+1/c)^2 * Real.exp (-c*X) := by
  have h1 : 1+X ≤ (1+1/c)*Real.exp (c*X) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (Real.add_one_le_exp (c*X)) (by positivity))
    rw [add_mul,one_mul,mul_add,← mul_assoc (1/c) c X,one_div_mul_cancel hc.ne',one_mul]
    linarith [mul_nonneg hc.le hx,one_div_pos.mpr hc]
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) h1 2)
    (Real.exp_pos _).le).trans_eq ?_
  rw [mul_pow,mul_assoc,sq (Real.exp _),← Real.exp_add,← Real.exp_add]
  congr 2
  ring

theorem domination {a : ℕ} (ha : 2 ≤ a) {z t ε : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) (p : Space) :
    unsigned a z t p ≤ gaussian a (3*(ε^2/3000)) p := by
  have hε1 := hzt.trans ((mul_le_of_le_one_right hz.le ht1).trans hz1.le)
  have hq := EdgeWall.lower ha hz hz1 zero_lt_one le_rfl ht ht1 hε
    (by simpa only [one_pow] using hε1) hzt p.2.2 p.1 p.2.1
  unfold unsigned gaussian energy
  exact Real.exp_le_exp.mpr (by linarith only [hq])

theorem signed_le {a : ℕ} (ha : 2 ≤ a) {z t ε L : ℝ}
    (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hε : 0 < ε) (hzt : ε ≤ z*t) (hl : 0 ≤ L) (p : Space) :
    let c := ε^2/3000
    |signed a z t L p| * (a:ℝ)^3 * (1+energy a p) ≤
      L*(1+1/c)^2 * gaussian a c p := by
  let c := ε^2/3000
  have hc : 0 < c := by unfold c; positivity
  have hm := energy_nonneg (Nat.cast_nonneg a) p
  have hy : |2*Real.sin (p.1/2)*Real.sin (L*p.1/2)| *(a:ℝ)^3 ≤ L*(1+energy a p) := by
    refine (mul_le_mul_of_nonneg_right (EdgeWall.sin_pair_bound L p.1 hl)
      (pow_nonneg (Nat.cast_nonneg a) 3)).trans ?_
    linarith only [mul_le_mul_of_nonneg_left (middle_le (Nat.cast_nonneg a) p) hl,hl,
      mul_nonneg hl hm]
  have hd := domination ha hz hz1 ht ht1 hε hzt p
  unfold signed density
  rw [abs_mul,abs_of_pos (Real.exp_pos _),mul_right_comm _ (Real.exp _) _]
  refine (mul_le_mul_of_nonneg_right (mul_le_mul hy hd (Real.exp_pos _).le
    (by positivity)) (by positivity : 0 ≤ 1+energy a p)).trans ?_
  calc
    _ = L*((1+energy a p)^2*Real.exp (-(3*c)*energy a p)) := by unfold gaussian c; ring
    _ ≤ _ := by
      rw [mul_assoc L ((1+1/c)^2)]
      exact mul_le_mul_of_nonneg_left (absorb hc hm) hl

end
end FixedRank.RealBox
