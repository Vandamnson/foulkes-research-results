import Cluster.Transform
import Cluster.Lower
import Cluster.Factors

/-! The signed Gaussian determinant and the mass of the centered kernel
give a uniform lower bound after scaling. The boundary estimate absorbs
the inverse powers of scale even when each shifted gap is only one. -/
namespace FixedRank.Cluster
open Blocks Contrast Decay Weighted TiltIntegral
open Extraction (average)

private theorem real_lower {X Y : ℂ} {S M Q B W : ℝ} (hs : 0 ≤ S)
    (hQ : 0 < Q) (hB : 0 < B) (hW : 0 ≤ W) (hm : Q * W ≤ M) (hy : B ≤ Y.re * S)
    (herr : ‖X - (M:ℂ) * Y‖ * S ≤ Q * B / 2 * W) :
    Q * B / 2 * W ≤ X.re * S := by
  have h := mul_le_mul_of_nonneg_right (Complex.re_le_norm ((M:ℂ) * Y - X)) hs
  rw [norm_sub_rev, Complex.sub_re, Complex.mul_re, Complex.ofReal_re,
    Complex.ofReal_im, zero_mul, sub_zero] at h
  have hl := mul_le_mul hm hy hB.le ((mul_nonneg hQ.le hW).trans hm)
  linarith only [h.trans herr, hl]

theorem principal_lower (d A : ℕ) {c D : ℝ} (hc : 0 < c) (hD : 0 ≤ D) :
    ∃ q : ℝ, 0 < q ∧ ∃ N : ℕ, ∀ a g : ℕ, N ≤ a → 1 ≤ a → g ≤ A*a →
      ∀ (l : Shape (d+1)) (x w : Fin (d+2) → ℝ) (K : ℝ), IsShape a g l →
      (∀ i, 0 < x i) → Antitone x → Regular a g x c K → Calibrated g x w →
      Balanced x (fun i => (a:ℝ)*w i - (l i:ℝ)) →
      (∀ i, |(a:ℝ)*w i - (l i:ℝ)| ≤ D * scale d a g) →
      q * weight x l (scale d a g) ≤
        (average (d+1) (principal a g x w l)).re * scale d a g ^ (d+1) := by
  have hf := floorRate_pos d hc
  have hF : 1 ≤ (factor d:ℝ)^2 :=
    one_le_pow₀ (Nat.one_le_cast.mpr (by unfold factor; omega))
  have hQ := floorConst_pos (d+2) D (floorRate d c) hF
  have hB := Separated.min_pos d
  let q := floorConst (d+2) D (floorRate d c) ((factor d:ℝ)^2) * Separated.minimumMass d / 2
  have hq : 0 < q := div_pos (mul_pos hQ hB) zero_lt_two
  obtain ⟨N,hN⟩ := surface_small d A hc hq
  refine ⟨q,hq,N,?_⟩
  intro a g hn ha hga l x w K hl hx ho hr hw hb hd
  obtain ⟨t,ht⟩ := spectrum hc hr hw
  obtain ⟨hs,hrates⟩ := spectrum_rates hc ha hr.degree ht
  have hs' := zero_lt_one.trans_le hs
  have hm : ∀ i j, x i = x j → (a:ℝ)*w i = (a:ℝ)*w j :=
    fun _ _ h => congrArg ((a:ℝ) * ·) (equal_mean hc hr hw h)
  have hmain := mainTerm_floor (x := x) (m := fun i => (a:ℝ)*w i) (t := t)
    (l := l) hD hf hF hs hl.1 hm hd (fun i => (hrates i).1) (fun i => (hrates i).2)
  have hmass := Separated.gaussian_mass hc ha hr hw
  refine real_lower (pow_pos hs' _).le hQ hB (weight_pos (x := x) hl.1 hs').le hmain hmass ?_
  have he := principal_error hc ha hl hx ho hr hw ht hb
  refine (mul_le_mul_of_nonneg_right he (pow_pos hs' _).le).trans ?_
  rw [weight, ← mul_div_assoc, le_div_iff₀ (pow_pos hs' _)]
  exact (hN a g (Blocks.count x) hn ha hga hs (Blocks.count_le x)).trans
    (le_mul_of_one_le_right hq.le (gapProduct_ge_one x l hl.1))

end FixedRank.Cluster

/-! Keep the common Gaussian and the internal alternating factors in the
principal term. The two errors come from the character approximation
and the normalized product between different radius classes. -/
namespace FixedRank.Cluster
open Blocks TiltIntegral
open Conditioned (wave wave_continuous continuous_anchor)
open Extraction (H average average_sub average_const_mul)
open Separated (gaussian gaussian_cont)
noncomputable section
variable {d : ℕ}

def leading (a g : ℕ) (x w : Fin (d+2) → ℝ) (l : Shape (d+1)) (θ : Fin (d+1) → ℝ) : ℂ :=
  (H a g x : ℂ) * (principal a g x w l θ * crossPerturb x (Fin.cons 0 θ))

theorem principal_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (a g : ℕ) (w : Fin (d+2) → ℝ) (l : Shape (d+1)) :
    Continuous (principal a g x w l) := by
  have hc : Continuous (TiltGaussian.coord w) := Contrast.lin_cont w
  exact ((gaussian_cont a g x w).mul
    ((wave_continuous.comp (hc.comp continuous_anchor)).pow a)).mul
      ((wall_continuous x hx ho l).comp continuous_anchor)

theorem leading_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (a g : ℕ) (w : Fin (d+2) → ℝ) (l : Shape (d+1)) :
    Continuous (leading a g x w l) :=
  continuous_const.mul ((principal_cont hx ho a g w l).mul (crossPerturb_cont hx))

theorem split_error {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (a g : ℕ) (w : Fin (d+2) → ℝ) (l : Shape (d+1)) :
    average (d+1) (fun θ => difference a g x w θ * U x l θ) =
      average (d+1) (integrand a g l x) - average (d+1) (leading a g x w l) := by
  rw [← average_sub (integrand_cont hx ho a g l) (leading_cont hx ho a g w l)]
  refine congrArg (average (d+1)) (funext fun θ => ?_)
  unfold difference model integrand U leading principal gaussian
  ring

theorem split_leading {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (a g : ℕ) (w : Fin (d+2) → ℝ) (l : Shape (d+1)) :
    average (d+1) (leading a g x w l) =
      (H a g x : ℂ) * (average (d+1) (principal a g x w l) +
        average (d+1) (fun θ => gaussian a g x w θ *
          (wave (TiltGaussian.coord w (Fin.cons 0 θ))^a * V x l θ))) := by
  have he : (fun θ => gaussian a g x w θ *
      (wave (TiltGaussian.coord w (Fin.cons 0 θ))^a * V x l θ)) =
      (fun θ => principal a g x w l θ * crossPerturb x (Fin.cons 0 θ) -
        principal a g x w l θ) := by
    funext θ
    unfold V principal
    ring
  have hp := principal_cont hx ho a g w l
  rw [he, average_sub (F := fun θ => principal a g x w l θ * crossPerturb x (Fin.cons 0 θ))
    (hp.mul (crossPerturb_cont hx)) hp, add_sub_cancel]
  exact average_const_mul _ _

theorem split_average {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (a g : ℕ) (w : Fin (d+2) → ℝ) (l : Shape (d+1)) :
    average (d+1) (integrand a g l x) =
      average (d+1) (fun θ => difference a g x w θ * U x l θ) +
        (H a g x : ℂ) * (average (d+1) (principal a g x w l) +
          average (d+1) (fun θ => gaussian a g x w θ *
            (wave (TiltGaussian.coord w (Fin.cons 0 θ))^a * V x l θ))) := by
  rw [split_error hx ho a g w l, ← split_leading hx ho a g w l, sub_add_cancel]

end
end FixedRank.Cluster

/-! Uniform bounds for the two actual characters at a common radius.
The gap weight is identical on the two sides up to a power of the scale. -/
namespace FixedRank.Cluster
open Blocks TiltIntegral Weighted Conditioned
open Extraction (H average)
open Separated (amp amp_pos drift drift_nonneg gaussian_control lower_arithmetic)
noncomputable section

theorem source_upper (d A : ℕ) {c : ℝ} (hc : 0 < c) (K : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → g ≤ A*a →
      ∀ (l : Shape (d+1)) (x : Fin (d+2) → ℝ), Antitone l → (∀ i, 0 < x i) → Antitone x →
      Regular a g x c K → ∀ ε : ℝ, 0 ≤ ε → ε ≤ 1 → Gap x (scale d a g) ε →
      value a g l x * scale d a g ^ (d+1) ≤ C * weight x l (scale d a g) * H a g x := by
  obtain ⟨D,hD,h⟩ := integrated_source d A (2*pairs (d+2)) hc K
  have hp := amp_pos d
  refine ⟨D * 4^pairs (d+2) * amp d, by positivity, ?_⟩
  intro a g ha hga l x hl hx ho hr ε he he1 hg
  have hs := scale_pos ha hr.degree
  have hw := weight_pos (x := x) hl hs
  have hu := (controlled hx ho hl hs he he1 hg).1
  refine (mul_le_mul_of_nonneg_right (Complex.re_le_norm (average (d+1) (integrand a g l x)))
    (pow_pos hs _).le).trans ?_
  refine (h a g ha hga x hr _ (by positivity) _ hu).trans ?_
  exact le_of_eq (by ring)

theorem target_lower (d A : ℕ) {c B : ℝ} (hc : 0 < c) (hB : 0 ≤ B) (K : ℝ) :
    ∃ M : ℝ, 0 < M ∧ ∃ η : ℝ, 0 < η ∧ η ≤ 1 ∧ ∃ N : ℕ, ∀ a g : ℕ,
      N ≤ a → g ≤ A*a → ∀ (l : Shape (d+1)) (x w : Fin (d+2) → ℝ),
      IsShape a g l → (∀ i, 0 < x i) → Antitone x → Regular a g x c K → Calibrated g x w →
      Contrast.Balanced x (fun i => (a:ℝ)*w i - (l i:ℝ)) →
      (∀ i, |(a:ℝ)*w i - (l i:ℝ)| ≤ B * scale d a g) →
      ∀ ε : ℝ, 0 ≤ ε → ε ≤ η → Gap x (scale d a g) ε →
      M * weight x l (scale d a g) * H a g x ≤ value a g l x * scale d a g ^ (d+1) := by
  obtain ⟨q,hq,P,hP⟩ := principal_lower d A hc hB
  obtain ⟨C,hC,herr⟩ := integrated_error d A (2*pairs (d+2)) hc K
  obtain ⟨D,hD,hdev⟩ := gaussian_control d A (1+2*pairs (d+2)) hc
  have hd := drift_nonneg d
  have ha0 := amp_pos d
  let J : ℝ := 4^pairs (d+2)
  have hJ : 0 < J := by unfold J; positivity
  let η := min 1 (q / 4 / (1 + J * drift d * D))
  have he0 : 0 < η := by unfold η; positivity
  have he1 : η ≤ 1 := min_le_left _ _
  obtain ⟨N,hN⟩ := exists_nat_gt ((C * J * amp d / (q / 4))^2)
  refine ⟨q/2,by positivity,η,he0,he1,N+P+1,?_⟩
  intro a g ha hga l x w hl hx ho h hw hb hnear ε he heη hg
  have ha' : 1 ≤ a := by omega
  have hs := scale_pos ha' h.degree
  let W := weight x l (scale d a g)
  have hW : 0 < W := weight_pos hl.1 hs
  have hr : 0 < Real.sqrt a := Real.sqrt_pos.mpr (Nat.cast_pos.mpr ha')
  have hA : C * J * amp d ≤ q / 4 * Real.sqrt a := by
    rw [mul_comm (q / 4), ← div_le_iff₀ (by positivity)]
    exact Real.le_sqrt_of_sq_le (hN.le.trans (Nat.cast_le.mpr (by omega)))
  have hE : ε * J * drift d * D ≤ q / 4 := by
    have h' := (le_div_iff₀ (by positivity : 0 < 1 + J * drift d * D)).mp
      (heη.trans (min_le_right _ _))
    linarith only [h', he]
  obtain ⟨hU,hV⟩ := controlled hx ho hl.1 hs he (heη.trans he1) hg
  have h₁ := herr a g ha' hga x w h hw (W * J * amp d) (by positivity) _ hU
  rw [split_error hx ho a g w l, split_leading hx ho a g w l] at h₁
  have hV' : Controlled a g (1+2*pairs (d+2)) (ε*W*J*drift d)
      (fun θ => wave (TiltGaussian.coord w (Fin.cons 0 θ))^a * V x l θ) := by
    intro θ hθ
    rw [norm_mul,norm_pow,wave_norm,one_pow,one_mul]
    exact hV θ hθ
  have h₂ := hdev a g ha' hga x w K h hw _ (by positivity) _ hV'
  have hm := hP a g (by omega) ha' hga l x w K hl hx ho h hw hb hnear
  have hE' : ε * W * J * drift d * D ≤ q * W / 4 := by
    linarith only [mul_le_mul_of_nonneg_right hE hW.le]
  have hA' : C * (W * J * amp d) ≤ q * W / 4 * Real.sqrt a := by
    linarith only [mul_le_mul_of_nonneg_right hA hW.le]
  exact lower_arithmetic (pow_pos hs _).le (regular_nonneg hc h) hr hm
    (h₂.trans hE') h₁ hA' rfl (by ring)

end
end FixedRank.Cluster
