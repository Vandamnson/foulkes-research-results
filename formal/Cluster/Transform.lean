import Blocks.Modes
import Blocks.Alternants
import Concentration.Error

/-! A uniform bound on the direction used in the Fourier boundary
estimate. It applies to all permutations, even before restricting
to the subgroup of a radius vector. -/
namespace FixedRank.Cluster
open Finset Blocks Contrast TiltIntegral
noncomputable section
variable {d a g : ℕ}

theorem centered_bound {l : Shape (d+1)} {x w : Fin (d+2) → ℝ}
    (ha : 1 ≤ a) (hg : d+2 ≤ g) (hl : IsShape a g l) (hw : Calibrated g x w)
    (π σ : Equiv.Perm (Fin (d+2))) (i : Fin (d+2)) :
    |centered l (fun j => (a:ℝ) * w j) π σ i| ≤ 4 * (a:ℝ) * g := by
  have hw' : w i ≤ g :=
    (single_le_sum (fun j _ => hw.nonneg j) (mem_univ i)).trans_eq hw.sum
  have hm := mul_le_mul_of_nonneg_left hw' (Nat.cast_nonneg a : (0:ℝ) ≤ a)
  have hm0 := mul_nonneg (Nat.cast_nonneg a : (0:ℝ) ≤ a) (hw.nonneg i)
  have hl' : (l (π i) : ℝ) ≤ (a:ℝ) * g := by
    exact_mod_cast (slot_le_mass l (π i)).trans_eq hl.2
  have hb (j : Fin (d+2)) : (j.val : ℝ) ≤ (a:ℝ) * g :=
    (Nat.cast_le.mpr (j.isLt.le.trans hg)).trans
      (le_mul_of_one_le_left (Nat.cast_nonneg _) (Nat.one_le_cast.mpr ha))
  have h₁ := Nat.cast_nonneg (α := ℝ) (l (π i))
  have h₂ := Nat.cast_nonneg (α := ℝ) (π i).val
  have h₃ := Nat.cast_nonneg (α := ℝ) (σ i).val
  simp only [centered, Proxy.atom, Int.cast_add, Int.cast_sub, Int.cast_natCast]
  apply abs_le.mpr
  constructor <;> linarith only [hm, hm0, hl', h₁, h₂, h₃, hb (π i), hb (σ i)]

theorem dual_bound {l : Shape (d+1)} {x w t : Fin (d+2) → ℝ} {c : ℝ}
    (hc : 0 < c) (ha : 1 ≤ a) (hg : d+2 ≤ g) (hl : IsShape a g l)
    (hw : Calibrated g x w) (ht : Spectrum a g x w t c)
    (π σ : Equiv.Perm (Fin (d+2))) (i : Fin (d+2)) :
    |dual (centered l (fun j => (a:ℝ) * w j) π σ) t i| ≤ 4 / floorRate d c := by
  have hf := floorRate_pos d hc
  have ha' : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hg' : 1 ≤ (g:ℝ) := Nat.one_le_cast.mpr (by omega)
  have ht' : floorRate d c * a * (g:ℝ) ≤ t i :=
    (mul_le_mul_of_nonneg_left (le_self_pow₀ hg' (by decide : 2 ≠ 0))
      (mul_pos hf ha').le).trans (ht.lower i)
  have hp : 0 < t i := (mul_pos (mul_pos hf ha') (zero_lt_one.trans_le hg')).trans_le ht'
  rw [dual, abs_div, abs_of_pos hp, div_le_div_iff₀ hp hf]
  calc
    _ ≤ (4 * (a:ℝ) * g) * floorRate d c :=
      mul_le_mul_of_nonneg_right (centered_bound ha hg hl hw π σ i) hf.le
    _ = 4 * (floorRate d c * a * (g:ℝ)) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left ht' (by norm_num)

theorem direction_bound {l : Shape (d+1)} {x w t : Fin (d+2) → ℝ} {c : ℝ}
    (hc : 0 < c) (ha : 1 ≤ a) (hg : d+2 ≤ g) (hl : IsShape a g l)
    (hw : Calibrated g x w) (ht : Spectrum a g x w t c)
    (π σ : Equiv.Perm (Fin (d+2))) :
    (∑ i, |relative (dual (centered l (fun j => (a:ℝ) * w j) π σ) t) i|) ≤
      8 * ((d:ℝ)+1) / floorRate d c := by
  have h := dual_bound hc ha hg hl hw ht π σ
  calc
    _ ≤ ∑ _i : Fin (d+1), (4 / floorRate d c + 4 / floorRate d c) := by
      refine sum_le_sum fun i _ => ?_
      rw [relative]
      exact (abs_sub _ _).trans (add_le_add (h i.succ) (h 0))
    _ = _ := by
      rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]
      ring

end
end FixedRank.Cluster

/-! Comparing the contrast eigenvalues and the angular scale. A single
power bound handles every possible number of internal pairs. -/
namespace FixedRank.Cluster
open Weighted Decay Contrast
variable {d a g : ℕ}

theorem spectrum_rates {x w t : Fin (d+2) → ℝ} {c : ℝ}
    (hc : 0 < c) (ha : 1 ≤ a) (hg : d+2 ≤ g) (ht : Spectrum a g x w t c) :
    1 ≤ scale d a g ∧ ∀ i, floorRate d c * scale d a g ^ 2 ≤ t i ∧
      t i ≤ (factor d:ℝ)^2 * scale d a g ^ 2 := by
  have hs : 1 ≤ Real.sqrt a := by
    simpa only [Real.sqrt_one] using Real.sqrt_le_sqrt (Nat.one_le_cast.mpr ha : (1:ℝ) ≤ a)
  have h₁ : (width d g:ℝ) ≤ g := Nat.cast_le.mpr (Nat.div_le_self g (d+2))
  have h₂ : (g:ℝ) ≤ (factor d:ℝ) * (width d g:ℝ) := by
    exact_mod_cast (Nat.le_succ g).trans (width_cover hg)
  refine ⟨one_le_mul_of_one_le_of_one_le (Nat.one_le_cast.mpr (width_pos hg)) hs, ?_⟩
  intro i
  rw [scale, mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
  constructor
  · refine le_trans ?_ (ht.lower i)
    rw [mul_comm ((width d g:ℝ)^2), ← mul_assoc]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Nat.cast_nonneg _) h₁ 2)
      (mul_nonneg (floorRate_pos d hc).le (Nat.cast_nonneg _))
  · refine (ht.upper i).trans ?_
    calc
      _ ≤ (a:ℝ) * ((factor d:ℝ) * (width d g:ℝ))^2 :=
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Nat.cast_nonneg _) h₂ 2)
          (Nat.cast_nonneg _)
      _ = _ := by ring

theorem height_bound (d A : ℕ) {k : ℕ} (ha : 1 ≤ a) (hga : g ≤ A*a)
    (hs : 1 ≤ scale d a g) (hk : k ≤ pairs (d+2)) :
    scale d a g ^ (d+1) * scale d a g ^ (2*k) ≤
      ((A:ℝ) * (a:ℝ)^2) ^ (d+1+2*pairs (d+2)) := by
  have hw : (width d g:ℝ) ≤ (A:ℝ) * a := by
    exact_mod_cast (Nat.div_le_self g (d+2)).trans hga
  have hr : Real.sqrt a ≤ a := by
    refine Real.sqrt_le_iff.mpr ⟨Nat.cast_nonneg _, ?_⟩
    exact le_self_pow₀ (Nat.one_le_cast.mpr ha) (by decide : 2 ≠ 0)
  have h : scale d a g ≤ (A:ℝ) * (a:ℝ)^2 := by
    rw [scale, pow_two, ← mul_assoc]
    exact mul_le_mul hw hr (Real.sqrt_nonneg _) (by positivity)
  rw [← pow_add]
  exact (pow_le_pow_right₀ hs (show d+1+2*k ≤ d+1+2*pairs (d+2) by omega)).trans
    (pow_le_pow_left₀ (zero_le_one.trans hs) h _)

end FixedRank.Cluster

/-! The normalized double alternating sum of the block frequencies.
Only the error from the compact box will be estimated term by term. -/
namespace FixedRank.Cluster
open Finset Blocks Contrast Conditioned
open Extraction (average average_const_mul shiftMode)
noncomputable section
variable {n d : ℕ}

def sign (π σ : Equiv.Perm (Fin n)) : ℂ :=
  ((Equiv.Perm.sign π : ℤ) : ℂ) * ((Equiv.Perm.sign σ : ℤ) : ℂ)

def combine (x : Fin n → ℝ) (f : Equiv.Perm (Fin n) → Equiv.Perm (Fin n) → ℂ) : ℂ :=
  ((subgroup x).card : ℂ)⁻¹ * ∑ π ∈ subgroup x, ∑ σ ∈ subgroup x, sign π σ * f π σ

theorem sign_norm (π σ : Equiv.Perm (Fin n)) : ‖sign π σ‖ = 1 := by
  rcases Int.units_eq_one_or (Equiv.Perm.sign π) with h|h <;>
    rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with k|k <;> simp [sign,h,k]

theorem combine_error {x : Fin n → ℝ} (f g : Equiv.Perm (Fin n) → Equiv.Perm (Fin n) → ℂ)
    {D : ℝ} (h : ∀ π ∈ subgroup x, ∀ σ ∈ subgroup x, ‖f π σ - g π σ‖ ≤ D) :
    ‖combine x f - combine x g‖ ≤ ((subgroup x).card : ℝ) * D := by
  have hn : 0 < ((subgroup x).card : ℝ) := Nat.cast_pos.mpr (card_pos.mpr (subgroup_nonempty x))
  rw [combine,combine,← mul_sub,norm_mul,norm_inv,Complex.norm_natCast,← sum_sub_distrib]
  rw [inv_mul_le_iff₀ hn]
  refine (norm_sum_le _ _).trans ?_
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun π hπ => ?_
  rw [← sum_sub_distrib]
  refine (norm_sum_le _ _).trans ?_
  rw [← nsmul_eq_mul, ← sum_const]
  refine sum_le_sum fun σ hσ => ?_
  rw [← mul_sub, norm_mul, sign_norm, one_mul]
  exact h π hπ σ hσ

theorem combine_main {x m t : Fin n → ℝ} (l : Fin n → ℕ) (hx : Antitone x)
    (hm : ∀ i j, x i = x j → m i = m j) (ht : ∀ i j, x i = x j → t i = t j)
    (z : ℂ) :
    combine x (fun π σ => (Real.exp (-normSq (centered l m π σ) t / 2):ℂ) * z) =
      (mainTerm x (fun i => (l i:ℝ)) m t : ℂ) * z := by
  have h := congrArg (fun r : ℝ => (r:ℂ)) (signed_gaussian l hx hm ht)
  simp only [Complex.ofReal_sum,Complex.ofReal_mul,Complex.ofReal_natCast,Complex.ofReal_intCast] at h
  have hn : ((subgroup x).card:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (card_pos.mpr (subgroup_nonempty x)).ne'
  unfold combine sign
  simp only [← mul_assoc, ← sum_mul]
  rw [h,inv_mul_cancel_left₀ hn]

def kernel (a g : ℕ) (x w : Fin (d+2) → ℝ) (k : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) :=
  Separated.gaussian a g x w θ * wave (lin (free k) θ)

def principal (a g : ℕ) (x w : Fin (d+2) → ℝ) (l : Fin (d+2) → ℕ) (θ : Fin (d+1) → ℝ) :=
  Separated.gaussian a g x w θ * wave (TiltGaussian.coord w (Fin.cons 0 θ)) ^ a *
    wall x l (Fin.cons 0 θ)

theorem average_principal (a g : ℕ) {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i)
    (ho : Antitone x) (w : Fin (d+2) → ℝ) (l : Fin (d+2) → ℕ) :
    average (d+1) (principal a g x w l) =
      combine x (fun π σ => average (d+1)
        (kernel a g x w (centered l (fun i => (a:ℝ) * w i) π σ))) := by
  let T := fun π σ θ => sign π σ * kernel a g x w (centered l (fun i => (a:ℝ) * w i) π σ) θ
  have hc (π σ) : Continuous (T π σ) :=
    continuous_const.mul ((Separated.gaussian_cont a g x w).mul
      (wave_continuous.comp (lin_cont _)))
  have he (θ) : principal a g x w l θ =
      ((subgroup x).card:ℂ)⁻¹ * ∑ π ∈ subgroup x, ∑ σ ∈ subgroup x, T π σ θ := by
    rw [principal,wall_expansion x hx ho,mul_left_comm,mul_sum]
    apply congrArg (((subgroup x).card:ℂ)⁻¹ * ·)
    refine sum_congr rfl fun π _ => ?_
    rw [mul_sum]
    refine sum_congr rfl fun σ _ => ?_
    unfold T kernel sign
    rw [← model_phase]
    ac_rfl
  rw [funext he,average_const_mul,Coupling.average_finsetSum (subgroup x) _
    (fun π => continuous_finsetSum _ fun σ _ => hc π σ)]
  unfold combine
  apply congrArg (((subgroup x).card:ℂ)⁻¹ * ·)
  refine sum_congr rfl fun π _ => ?_
  rw [Coupling.average_finsetSum (subgroup x) _ (hc π)]
  exact sum_congr rfl fun σ _ => average_const_mul _ _

end
end FixedRank.Cluster

/-! Only the face error is summed in absolute value over independent
permutations. Its exponential decay absorbs even the smallest gap scale. -/
namespace FixedRank.Cluster
open Blocks Contrast Decay Weighted TiltIntegral Filter
open Extraction (average)
noncomputable section
variable {d a g : ℕ}

def surface (d : ℕ) (c : ℝ) :=
  (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ) * (8 * ((d:ℝ)+1) / floorRate d c)

theorem principal_error {c K : ℝ} (hc : 0 < c) (ha : 1 ≤ a)
    {x w t : Fin (d+2) → ℝ} {l : Shape (d+1)} (hl : IsShape a g l)
    (hx : ∀ i, 0 < x i) (ho : Antitone x) (hr : Regular a g x c K)
    (hw : Calibrated g x w) (ht : Spectrum a g x w t c)
    (hb : Balanced x (fun i => (a:ℝ)*w i - (l i:ℝ))) :
    ‖average (d+1) (principal a g x w l) -
      (mainTerm x (fun i => (l i:ℝ)) (fun i => (a:ℝ)*w i) t:ℂ) *
        average (d+1) (Separated.gaussian a g x w)‖ ≤
      surface d c * Real.exp (-((a:ℝ) * (c * rate d))) := by
  have hm : ∀ i j, x i = x j → (a:ℝ)*w i = (a:ℝ)*w j :=
    fun _ _ h => congrArg ((a:ℝ) * ·) (equal_mean hc hr hw h)
  have hf := floorRate_pos d hc
  rw [average_principal a g hx ho, ← combine_main l ho hm ht.same, surface, mul_assoc]
  refine le_trans (combine_error _ _ ?_) (mul_le_mul_of_nonneg_right
    (Nat.cast_le.mpr (Finset.card_le_univ (subgroup x))) (by positivity))
  intro π hπ σ hσ
  exact (Contrast.transform hc ha hr hw ht (balanced_centered hπ hσ hb)).trans
    (mul_le_mul_of_nonneg_right (direction_bound hc ha hr.degree hl hw ht π σ)
      (Real.exp_pos _).le)

theorem surface_small (d A : ℕ) {c η : ℝ} (hc : 0 < c) (hη : 0 < η) :
    ∃ N : ℕ, ∀ a g k : ℕ, N ≤ a → 1 ≤ a → g ≤ A*a → 1 ≤ scale d a g →
      k ≤ pairs (d+2) →
      surface d c * Real.exp (-((a:ℝ) * (c * rate d))) *
        scale d a g ^ (d+1) * scale d a g ^ (2*k) ≤ η := by
  let p := d+1+2*pairs (d+2)
  have hr := rate_pos d
  have hf := floorRate_pos d hc
  have ht := (Concentration.polynomial_exp_zero (2*p) (mul_pos hc hr)).const_mul
    (surface d c * (A:ℝ)^p)
  rw [mul_zero] at ht
  obtain ⟨N,hN⟩ := eventually_atTop.1 (ht.eventually (gt_mem_nhds hη))
  refine ⟨N,?_⟩
  intro a g k hn ha hga hs hk
  have hu : 0 ≤ surface d c := by unfold surface; positivity
  have hb := height_bound d A ha hga hs hk
  have hv : (a:ℝ)^(2*p) ≤ ((a:ℝ)+1)^(2*p) :=
    pow_le_pow_left₀ (by positivity) (by linarith) _
  rw [mul_assoc _ (scale d a g ^ (d+1))]
  refine le_trans (mul_le_mul_of_nonneg_left hb (by positivity)) ?_
  rw [mul_pow, ← pow_mul, show -((a:ℝ)*(c*rate d)) = -(c*rate d)*a by ring]
  refine le_trans ?_ (hN a hn).le
  change _ ≤ surface d c * (A:ℝ)^p * (((a:ℝ)+1)^(2*p) * Real.exp (-(c*rate d)*a))
  refine le_trans ?_ (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right hv (Real.exp_pos _).le) (by positivity))
  unfold p
  exact le_of_eq (by ring)

end
end FixedRank.Cluster
