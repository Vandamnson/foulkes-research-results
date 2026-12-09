import Contrast.Basics
import BoxFlux.Estimate

namespace FixedRank.Contrast
open Finset
noncomputable section

variable {n : ℕ}

def Balanced (x k : Fin n → ℝ) : Prop :=
  ∀ f : Fin n → ℝ, (∀ i j, x i = x j → f i = f j) → ∑ i, k i * f i = 0

def Swaps (x : Fin n → ℝ) (C : Fin n → Fin n → ℝ) : Prop :=
  ∀ i j, x i = x j → ∀ p q, C (Equiv.swap i j p) (Equiv.swap i j q) = C p q

theorem action {x k t : Fin n → ℝ} {C : Fin n → Fin n → ℝ}
    (hs : Swaps x C) (hk : Balanced x k)
    (ht : ∀ i j, i ≠ j → x i = x j → t i = C i i - C i j) (i : Fin n) :
    ∑ j, C i j * k j = t i * k i := by
  have hf : ∀ p q, x p = x q →
      C i p - (if p = i then t i else 0) = C i q - (if q = i then t i else 0) := by
    intro p q hpq
    by_cases hne : p = q
    · rw [hne]
    by_cases hp : p = i
    · have hq : ¬ q = i := fun h => hne (hp.trans h.symm)
      have e1 : (if p = i then t i else 0) = t i := by simp [hp]
      have e2 : (if q = i then t i else 0) = 0 := by simp [hq]
      have h := ht p q hne hpq
      rw [hp] at h
      rw [e1, e2, hp, h]
      ring
    · by_cases hq : q = i
      · have e1 : (if p = i then t i else 0) = 0 := by simp [hp]
        have e2 : (if q = i then t i else 0) = t i := by simp [hq]
        have h := ht q p (fun h => hne h.symm) hpq.symm
        rw [hq] at h
        rw [e1, e2, hq, h]
        ring
      · have e1 : (if p = i then t i else 0) = 0 := by simp [hp]
        have e2 : (if q = i then t i else 0) = 0 := by simp [hq]
        have h := hs p q hpq i p
        rw [Equiv.swap_apply_of_ne_of_ne (Ne.symm hp) (Ne.symm hq),
          Equiv.swap_apply_left] at h
        rw [e1, e2, h]
  have key : ∑ j, k j * (C i j - (if j = i then t i else 0)) = 0 :=
    hk (fun j => C i j - (if j = i then t i else 0)) hf
  have h2 : ∑ j, k j * (if j = i then t i else 0) = k i * t i := by
    rw [Finset.sum_eq_single i]
    · simp
    · intro b _ hb
      simp [hb]
    · intro h
      exact absurd (Finset.mem_univ i) h
  simp only [mul_sub, Finset.sum_sub_distrib] at key
  rw [h2] at key
  have hc : ∑ j, C i j * k j = ∑ j, k j * C i j :=
    Finset.sum_congr rfl (fun j _ => mul_comm _ _)
  rw [hc]
  linear_combination key

theorem rates {x : Fin n → ℝ} {C : Fin n → Fin n → ℝ} (hs : Swaps x C) (fallback : ℝ) :
    ∃ t : Fin n → ℝ, (∀ i j, x i = x j → t i = t j) ∧
      (∀ i j, i ≠ j → x i = x j → t i = C i i - C i j) ∧
      (∀ i, t i = fallback ∨ ∃ j, i ≠ j ∧ x i = x j ∧ t i = C i i - C i j) := by
  have indep : ∀ i j j', i ≠ j → x i = x j → i ≠ j' → x i = x j' → C i j = C i j' := by
    intro i j j' hij hx hij' hx'
    by_cases hjj : j = j'
    · rw [hjj]
    · have h := hs j j' (hx.symm.trans hx') i j
      rw [Equiv.swap_apply_of_ne_of_ne hij hij', Equiv.swap_apply_left] at h
      exact h.symm
  have hex : ∀ i, ∃ s : ℝ, (∀ j, i ≠ j → x i = x j → s = C i i - C i j) ∧
      (s = fallback ∨ ∃ j, i ≠ j ∧ x i = x j ∧ s = C i i - C i j) := by
    intro i
    by_cases h : ∃ j, i ≠ j ∧ x i = x j
    · obtain ⟨j, hij, hx⟩ := h
      refine ⟨C i i - C i j, fun j' hij' hx' => ?_, Or.inr ⟨j, hij, hx, rfl⟩⟩
      rw [indep i j j' hij hx hij' hx']
    · exact ⟨fallback, fun j hij hx => absurd ⟨j, hij, hx⟩ h, Or.inl rfl⟩
  choose t ht1 ht2 using hex
  refine ⟨t, ?_, ht1, ht2⟩
  intro i j hx
  by_cases hij : i = j
  · rw [hij]
  · rw [ht1 i j hij hx, ht1 j i (Ne.symm hij) hx.symm]
    have h1 := hs i j hx i i
    rw [Equiv.swap_apply_left] at h1
    have h2 := hs i j hx i j
    rw [Equiv.swap_apply_left, Equiv.swap_apply_right] at h2
    rw [h1, h2]

end
end FixedRank.Contrast

/-! Lift a frequency to the dual direction for the full matrix and
translate that direction to make the anchored coordinate vanish.
The zero row sums of the covariance remove the common translation. -/
namespace FixedRank.Contrast
open Finset TiltIntegral
noncomputable section
variable {n d a g : ℕ}

def relative (u : Fin (n+1) → ℝ) (i : Fin n) := u i.succ - u 0
def free (k : Fin (n+1) → ℝ) (i : Fin n) := k i.succ
def dual (k t : Fin n → ℝ) (i : Fin n) := k i / t i
def normSq (k t : Fin n → ℝ) := ∑ i, k i ^ 2 / t i

theorem normSq_nonneg (k : Fin n → ℝ) {t : Fin n → ℝ} (ht : ∀ i, 0 < t i) :
    0 ≤ normSq k t :=
  sum_nonneg fun i _ => div_nonneg (sq_nonneg _) (ht i).le

theorem balance_sum {x k : Fin n → ℝ} (hk : Balanced x k) : ∑ i, k i = 0 := by
  simpa only [mul_one] using hk (fun _ => 1) (fun _ _ _ => rfl)

theorem balanced_dual {x k t : Fin n → ℝ} (hk : Balanced x k)
    (ht : ∀ i j, x i = x j → t i = t j) : Balanced x (dual k t) := by
  intro f hf
  have h := hk (fun i => f i / t i) (fun i j he => by rw [hf i j he, ht i j he])
  refine Eq.trans (sum_congr rfl fun i _ => ?_) h
  unfold dual
  ring

theorem translation (u z : Fin (n+1) → ℝ) (hz : ∑ i, z i = 0) :
    (∑ i, relative u i * free z i) = ∑ i, u i * z i := by
  have hh : (∑ i, (u i - u 0) * z i) = ∑ i, u i * z i := by
    simp_rw [sub_mul]
    rw [sum_sub_distrib, ← mul_sum, hz, mul_zero, sub_zero]
  rw [Fin.sum_univ_succ] at hh
  simpa only [sub_self, zero_mul, zero_add, relative, free] using hh

theorem dual_product {k x : Fin (n+1) → ℝ} (hk : Balanced x k) (t : Fin (n+1) → ℝ) :
    ∑ i, relative (dual k t) i * free k i = normSq k t := by
  rw [translation _ _ (balance_sum hk)]
  exact sum_congr rfl fun i _ => by unfold dual; ring

theorem dual_action {x w k t : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c)
    (hr : Regular a g x c K) (hw : Calibrated g x w) (hk : Balanced x k)
    (ht : ∀ i j, x i = x j → t i = t j) (hp : ∀ i, 0 < t i)
    (he : ∀ i j, i ≠ j → x i = x j → t i = cov a g x w i i - cov a g x w i j)
    (θ : Fin (d+1) → ℝ) :
    ∑ i, relative (dual k t) i * grad a g x w i θ = lin (free k) θ := by
  have hs : Swaps x (cov a g x w) := fun _ _ h => swap_invariant hc hr hw h
  let u := dual k t
  have hrow (j : Fin (d+1)) :
      ∑ i : Fin (d+1), relative u i * cov a g x w i.succ j.succ = k j.succ := by
    simp_rw [symmetric a g x w _ j.succ]
    change (∑ i, relative u i * free (cov a g x w j.succ) i) = _
    rw [translation _ _ (cov_sum a g x w hw.sum _)]
    rw [show (∑ i, u i * cov a g x w j.succ i) = ∑ i, cov a g x w j.succ i * u i
      from sum_congr rfl fun _ _ => mul_comm _ _]
    exact (action hs (balanced_dual hk ht) he j.succ).trans (mul_div_cancel₀ _ (hp _).ne')
  unfold grad lin
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  exact sum_congr rfl fun j _ => by rw [← sum_mul, hrow]; rfl

end
end FixedRank.Contrast

/-! Each equal-radius class has one covariance eigenvalue on its
contrast subspace. A singleton contributes no contrast, and its
assigned value is harmless. -/
namespace FixedRank.Contrast
open Finset TiltIntegral Decay
noncomputable section
variable {d a g : ℕ}

def floorRate (d : ℕ) (c : ℝ) :=
  min 1 (c / (((d+2:ℕ):ℝ) * (((d+2:ℕ):ℝ)+1)))

theorem floorRate_pos (d : ℕ) {c : ℝ} (hc : 0 < c) : 0 < floorRate d c := by
  unfold floorRate
  positivity

structure Spectrum (a g : ℕ) (x w t : Fin (d+2) → ℝ) (c : ℝ) : Prop where
  same : ∀ i j, x i = x j → t i = t j
  diff : ∀ i j, i ≠ j → x i = x j → t i = cov a g x w i i - cov a g x w i j
  lower : ∀ i, floorRate d c * a * (g:ℝ)^2 ≤ t i
  upper : ∀ i, t i ≤ (a:ℝ) * (g:ℝ)^2

theorem spectrum {x w : Fin (d+2) → ℝ} {c K : ℝ}
    (hc : 0 < c) (hr : Regular a g x c K) (hw : Calibrated g x w) :
    ∃ t, Spectrum a g x w t c := by
  have hs : Swaps x (cov a g x w) := fun _ _ h => swap_invariant hc hr hw h
  obtain ⟨t,ht,he,hu⟩ := rates hs ((a:ℝ)*g^2)
  have hb (i) : floorRate d c * a * (g:ℝ)^2 ≤ t i ∧ t i ≤ (a:ℝ) * (g:ℝ)^2 := by
    rcases hu i with hi | ⟨j,hij,hx,hi⟩
    · rw [hi, mul_assoc]
      exact ⟨mul_le_of_le_one_left (by positivity) (min_le_left _ _),le_rfl⟩
    · have hdiag := hs i j hx i i
      rw [Equiv.swap_apply_left] at hdiag
      have hpair := pair_bounds hc hr hij (equal_mean hc hr hw hx) hdiag.symm
      rw [hi]
      refine ⟨le_trans ?_ hpair.1, hpair.2⟩
      let n := ((d+2:ℕ):ℝ)
      have hn : 0 < n := by unfold n; positivity
      have hl : floorRate d c ≤ c / (n * (n+1)) := min_le_right _ _
      calc
        _ ≤ c / (n * (n+1)) * a * (g:ℝ)^2 := by gcongr
        _ ≤ c / (n * (n+1)) * a * ((g:ℝ)*((g:ℝ)+n)) := by
          rw [sq]
          gcongr
          exact le_add_of_nonneg_right hn.le
        _ = _ := by unfold Moments.variance n; ring
  exact ⟨t,ht,he,fun i => (hb i).1,fun i => (hb i).2⟩

theorem face_bound {x w : Fin (d+2) → ℝ} {c K : ℝ}
    (hc : 0 < c) (hr : Regular a g x c K) (hw : Calibrated g x w)
    (i : Fin (d+1)) (θ : Fin (d+1) → ℝ) (hθ : ∀ j, |θ j| ≤ Real.pi)
    (hi : |θ i| = Real.pi) :
    Real.exp (-((a:ℝ) * quadratic g x w θ)) ≤ Real.exp (-((a:ℝ) * (c * rate d))) := by
  have hl : c * loss d g (radius θ) ≤ quadratic g x w θ :=
    (TiltGaussian.ordinary_gaussian hc hr.weights hw.nonneg hw.sum hw.marks
      hr.degree hr.first hr.second θ hθ).1
  have hw' : (1:ℝ) ≤ width d g := Nat.one_le_cast.mpr (width_pos hr.degree)
  have hpi : 1 ≤ |radius θ| :=
    ((one_le_two.trans Real.two_le_pi).trans (hi.ge.trans (radius_le θ i))).trans (le_abs_self _)
  rw [loss, min_eq_left (one_le_mul_of_one_le_of_one_le hw' hpi), one_pow, mul_one] at hl
  exact Real.exp_le_exp.mpr (neg_le_neg (mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg _)))

theorem transform {x w t k : Fin (d+2) → ℝ} {c K : ℝ} (hc : 0 < c) (ha : 1 ≤ a)
    (hr : Regular a g x c K) (hw : Calibrated g x w) (ht : Spectrum a g x w t c)
    (hk : Balanced x k) :
    let E := fun θ => (a:ℝ) * quadratic g x w θ
    ‖Extraction.average (d+1) (fun θ => (Real.exp (-E θ):ℂ) * Conditioned.wave (lin (free k) θ)) -
        (Real.exp (-normSq k t / 2) : ℂ) *
          Extraction.average (d+1) (fun θ => (Real.exp (-E θ):ℂ))‖ ≤
      (∑ i, |relative (dual k t) i|) * Real.exp (-((a:ℝ) * (c * rate d))) := by
  intro E
  have hap : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hgp : 0 < (g:ℝ) := Nat.cast_pos.mpr (lt_of_lt_of_le (by omega) hr.degree)
  have hp : ∀ i, 0 < t i := fun i =>
    (mul_pos (mul_pos (floorRate_pos d hc) hap) (pow_pos hgp 2)).trans_le (ht.lower i)
  rw [← BoxFlux.endpoints]
  exact BoxFlux.transfer E (lin (free k)) (grad a g x w) (free k) (relative (dual k t))
    (normSq_nonneg k hp) (Real.exp_pos _).le (quadratic_continuous a g x w) (lin_cont _)
    (grad_cont a g x w) (energy_deriv a g x w) (lin_deriv _) (dual_product hk t)
    (dual_action hc hr hw hk ht.same hp ht.diff) (face_bound hc hr hw)

end
end FixedRank.Contrast
