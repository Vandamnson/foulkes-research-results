import Diagonal.Signed
import Window.Bounds

/-! Real parts of the two estimates, rescaled at the contrast standard
deviation. The same shape factor will control the error and the main term. -/
namespace FixedRank.Window
open Weighted Extraction Decay Central Moments
noncomputable section
variable {d a g : ℕ}

def spread (d a g : ℕ) : ℝ := (a:ℝ) * variance (d+2) g
def centerRow (d a g : ℕ) : ℝ := (a:ℝ)*g/((d+2:ℕ):ℝ)
def size (d a g : ℕ) : ℝ := H a g (fun _ : Fin (d+2) => 1)

def normCoeff (a g : ℕ) (l : Shape (d+1)) : ℝ := (coeff a g l:ℝ) / size d a g
def gaussianCore (l : Shape (d+1)) (μ t : ℝ) : ℝ :=
  gaussShift (fun i => (l i : ℝ)) μ t 1 * gaussianProduct (fun i => (l i : ℝ)) t

theorem real_error {l : Shape (d+1)} :
    |normCoeff a g l - (gaussianIntegral a g l).re| ≤
      ‖(coeff a g l : ℂ) / (H a g (fun _ : Fin (d+2) => 1) : ℂ) - gaussianIntegral a g l‖ := by
  have he : (normCoeff a g l : ℂ) =
      (coeff a g l : ℂ) / (H a g (fun _ : Fin (d+2) => 1) : ℂ) := by
    rw [normCoeff, size, Complex.ofReal_div, Complex.ofReal_intCast]
  rw [← he]
  simpa only [Complex.sub_re, Complex.ofReal_re] using
    Complex.abs_re_le_norm ((normCoeff a g l : ℂ) - gaussianIntegral a g l)

theorem real_integral {l : Shape (d+1)} (hl : IsShape a g l) (ht : 1 ≤ spread d a g) :
    let t := spread d a g
    |Diagonal.mass (((d+2:ℕ):ℝ)*t) * (gaussianIntegral a g l).re -
      Diagonal.mass t ^ (d+2) * gaussianCore l (centerRow d a g) t| ≤
      (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ) * Diagonal.diagonalError (d+1) t := by
  have h := Diagonal.signed_integral hl ht
  dsimp only at h
  have he := (Complex.abs_re_le_norm _).trans h
  rw [← Complex.ofReal_pow] at he
  simp only [Complex.sub_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero] at he
  exact he

theorem scaled_integral {l : Shape (d+1)} (hl : IsShape a g l) (ht : 1 ≤ spread d a g) :
    let t := spread d a g
    |beta d * Real.sqrt t ^ order d * (gaussianIntegral a g l).re -
      alpha d * t ^ pairs (d+2) * gaussianCore l (centerRow d a g) t| ≤
      (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ) * Diagonal.diagonalError (d+1) t *
        Real.sqrt t ^ (order d + 1) := by
  intro t
  have ht0 : 0 < t := zero_lt_one.trans_le ht
  have h := real_integral hl ht
  dsimp only at h
  have he := mul_le_mul_of_nonneg_right h (pow_nonneg (Real.sqrt_nonneg t) (order d+1))
  rw [← abs_of_nonneg (pow_nonneg (Real.sqrt_nonneg t) (order d+1))] at he
  rw [← abs_mul, sub_mul, mul_right_comm _ (gaussianIntegral a g l).re,
    mul_right_comm _ (gaussianCore l _ _), scaled_diagonal d ht0, scaled_full d ht0,
    abs_of_nonneg (pow_nonneg (Real.sqrt_nonneg t) (order d+1))] at he
  exact he

end
end FixedRank.Window

namespace FixedRank.Window
open Weighted Extraction Decay Central Moments Diagonal Walls
noncomputable section
variable {d a g : ℕ}

def multiplier (d a g : ℕ) : ℝ := beta d * Real.sqrt (spread d a g) ^ order d

def prediction (a g : ℕ) (l : Shape (d+1)) : ℝ :=
  alpha d * spread d a g ^ pairs (d+2) * gaussianCore l (centerRow d a g) (spread d a g)

theorem spread_lower (a : ℕ) (hg : d+2 ≤ g) : (a:ℝ) ≤ spread d a g :=
  le_mul_of_one_le_right (Nat.cast_nonneg _) (variance_one hg)

theorem multiplier_pos (ha : 1 ≤ a) (hg : d+2 ≤ g) : 0 < multiplier d a g :=
  mul_pos (beta_pos _) (pow_pos (Real.sqrt_pos.mpr
    ((Nat.cast_pos.mpr ha).trans_le (spread_lower a hg))) _)

theorem perm_one (n : ℕ) : (1:ℝ) ≤ Fintype.card (Equiv.Perm (Fin n)) :=
  Nat.one_le_cast.mpr Fintype.card_pos

theorem wallScale_le (l : Shape (d+1)) (hl : Antitone l) :
    wallScale l ≤ gaps (wallIndex l) := by
  apply mul_le_of_le_one_left (Proxy.gapScale_pos _ hl).le
  exact inv_le_one_of_one_le₀ (perm_one _)

theorem scaled_character (d A : ℕ) (hd : 1 ≤ d) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → threshold d A ≤ g → a ≤ A*g → g ≤ A*a →
      ∀ l : Shape (d+1), IsShape a g l →
      |multiplier d a g * normCoeff a g l - multiplier d a g * (gaussianIntegral a g l).re| *
        Real.sqrt a ≤ gaps (wallIndex l) * C := by
  obtain ⟨C,hC,h⟩ := signed_gaussian d A hd
  have hb := beta_pos d
  have hf : 0 < (factor d:ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  refine ⟨beta d * (factor d:ℝ)^order d * C, by positivity, ?_⟩
  intro a g ha hg hag hga l hl
  have hg' := (ratio_bounds hd hg hag).1
  have hm := multiplier_pos ha hg'
  have hw := wallScale_le l hl.1
  have he := (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (real_error (a := a) (g := g) (l := l)) (pow_pos (scale_pos ha hg') (order d)).le)
      (Real.sqrt_nonneg _)).trans ((h a g ha hg hag hga l hl).trans
        (mul_le_mul_of_nonneg_right hw hC.le))
  have hu : multiplier d a g ≤ beta d * (factor d:ℝ)^order d * scale d a g ^ order d := by
    unfold multiplier spread
    rw [mul_assoc, ← mul_pow]
    exact mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (Real.sqrt_nonneg _) (root_le_scale hg' a) _) hb.le
  rw [← mul_sub, abs_mul, abs_of_pos hm]
  apply (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hu
    (abs_nonneg _)) (Real.sqrt_nonneg _)).trans
  calc
    _ = beta d * (factor d:ℝ)^order d *
        (|normCoeff a g l - (gaussianIntegral a g l).re| * scale d a g ^ order d * Real.sqrt a) := by ring
    _ ≤ beta d * (factor d:ℝ)^order d * (gaps (wallIndex l) * C) :=
      mul_le_mul_of_nonneg_left he (by positivity)
    _ = _ := by ring

end
end FixedRank.Window

namespace FixedRank.Window
open Weighted Extraction Decay Central Moments Diagonal Walls
noncomputable section

theorem scaled_tail (d : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → d+2 ≤ g →
      ∀ l : Shape (d+1), IsShape a g l →
      |multiplier d a g * (gaussianIntegral a g l).re - prediction a g l| *
        Real.sqrt a ≤ gaps (wallIndex l) * C := by
  obtain ⟨C,hC,h⟩ := tail_decay (d+1) (order d+2)
  let P := (Fintype.card (Equiv.Perm (Fin (d+2))) : ℝ)
  have hp : 0 < P := zero_lt_one.trans_le (perm_one _)
  refine ⟨P*C, mul_pos hp hC, ?_⟩
  intro a g ha hg l hl
  let t := spread d a g
  have hta : (a:ℝ) ≤ t := spread_lower a hg
  have ht : 1 ≤ t := (Nat.one_le_cast.mpr ha).trans hta
  have hh : |multiplier d a g * (gaussianIntegral a g l).re - prediction a g l| ≤
      P * diagonalError (d+1) t * Real.sqrt t ^ (order d+1) := scaled_integral hl ht
  apply (mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hta) (abs_nonneg _)).trans
  apply (mul_le_mul_of_nonneg_right hh (Real.sqrt_nonneg _)).trans
  rw [mul_assoc (P * _), ← pow_succ, mul_assoc]
  exact (mul_le_mul_of_nonneg_left (h t ht) hp.le).trans
    (le_mul_of_one_le_left (mul_pos hp hC).le (gaps_one l hl.1))

theorem approximation (d A : ℕ) (hd : 1 ≤ d) :
    ∃ C : ℝ, 0 < C ∧ ∀ a g : ℕ, 1 ≤ a → threshold d A ≤ g → a ≤ A*g → g ≤ A*a →
      ∀ l : Shape (d+1), IsShape a g l →
      |multiplier d a g * normCoeff a g l - prediction a g l| ≤ gaps (wallIndex l) * C / Real.sqrt a := by
  obtain ⟨C,hC,h⟩ := scaled_character d A hd
  obtain ⟨D,hD,h'⟩ := scaled_tail d
  refine ⟨C+D, add_pos hC hD, ?_⟩
  intro a g ha hg hag hga l hl
  rw [le_div_iff₀ (Real.sqrt_pos.mpr (Nat.cast_pos.mpr ha)), mul_add]
  have he := abs_sub_le (multiplier d a g * normCoeff a g l)
    (multiplier d a g * (gaussianIntegral a g l).re) (prediction a g l)
  apply (mul_le_mul_of_nonneg_right he (Real.sqrt_nonneg _)).trans
  rw [add_mul]
  exact add_le_add (h a g ha hg hag hga l hl)
    (h' a g ha (ratio_bounds hd hg hag).1 l hl)

end
end FixedRank.Window
