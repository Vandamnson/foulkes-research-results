import WeightedCycles.Step
import Mathlib.Tactic.Linarith

namespace FixedRank.WeightedCycles
open Finset Concentration Conditioned
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem err_zero_aux (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) : err r w z 0 = 0 := by
  unfold err
  rw [cChar_zero, charSum_zero]
  simp

theorem totalErr_zero_aux (r : ι → ℝ) (w : ι → ℂ) (z : ℂ) : totalErr r w z 0 = 0 := by
  unfold totalErr markedErr
  simp [Cycles.marked_zero, TiltGain.marked_zero]

theorem joint {r : ι → ℝ} {w : ι → ℂ} {z : ℂ} {D q : ℝ} {a : ℕ}
    (hr : ∀ v, 0 ≤ r v) (hr1 : ∀ v, r v ≤ 1) (hw : ∀ v, ‖w v‖ ≤ r v)
    (hz : (∑ v, w v) = z * ((∑ v, r v : ℝ) : ℂ)) (hD : 0 ≤ D)
    (hd : ∀ v, ‖w v - z * (r v : ℂ)‖ ≤ D * r v) (hq : 1/2 ≤ q)
    (hpos : 0 < ∑ v, r v)
    (hM : 4*(a:ℝ) ≤ ∑ v, r v)
    (hslack : ‖z‖ * (∑ v, r v) + 9*a ≤ q * (∑ v, r v)) (k : ℕ) (hk : k ≤ a) :
    ‖err r w z k‖ ≤ D * q^k * charSum r k ∧
      totalErr r w z k ≤ 8 * D * q^k * k * charSum r k := by
  have hM0 : 0 ≤ ∑ v, r v := le_of_lt hpos
  have hq0 : 0 < q := by linarith
  have hzq : ‖z‖ ≤ q := by
    by_contra hcon
    replace hcon := not_le.mp hcon
    have h1 := mul_lt_mul_of_pos_right hcon hpos
    have h9 : (0:ℝ) ≤ 9 * (a:ℝ) := by positivity
    linarith
  have hw1 : ∀ v, ‖w v‖ ≤ 1 := fun v => (hw v).trans (hr1 v)
  have hd1 : ∀ v, ‖w v - z * (r v : ℂ)‖ ≤ D := fun v =>
    (hd v).trans (mul_le_of_le_one_right hD (hr1 v))
  revert hk
  induction k with
  | zero =>
    intro _
    refine ⟨?_, ?_⟩
    · rw [err_zero_aux, norm_zero, charSum_zero, pow_zero]
      linarith
    · rw [totalErr_zero_aux]
      simp
  | succ k ih =>
    intro hk
    obtain ⟨ihE, ihT⟩ := ih (Nat.le_of_succ_le hk)
    have hkaR : (k:ℝ) + 1 ≤ (a:ℝ) := by exact_mod_cast hk
    have hk1 : (0:ℝ) < (k:ℝ) + 1 := by positivity
    have hRk : 0 ≤ charSum r k := TiltGain.char_nonneg hr k
    have hRk1 : 0 ≤ charSum r (k+1) := TiltGain.char_nonneg hr (k+1)
    have hlow := TiltGain.char_lower hr k
    have hqk : 0 ≤ q^k := pow_nonneg hq0.le k
    have hzk : ‖z‖^k ≤ q^k := pow_le_pow_left₀ (norm_nonneg _) hzq k
    have hDq : 0 ≤ D * q^k := mul_nonneg hD hqk
    have hX : 0 ≤ D * q^k * charSum r k := mul_nonneg hDq hRk
    have hY : 0 ≤ D * q^k * ((k:ℝ)+1) * charSum r (k+1) :=
      mul_nonneg (mul_nonneg hDq hk1.le) hRk1
    -- error step ingredients
    have hE := err_le hr hw1 hz hd1 k
    have h1 : (∑ v, r v) * ‖z‖ * ‖err r w z k‖ ≤
        (∑ v, r v) * ‖z‖ * (D * q^k * charSum r k) :=
      mul_le_mul_of_nonneg_left ihE (mul_nonneg hM0 (norm_nonneg z))
    have h2 : D * ‖z‖^k * (k:ℝ) * charSum r k ≤ D * q^k * (k:ℝ) * charSum r k :=
      mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hzk hD)
          (Nat.cast_nonneg k)) hRk
    have h3 : ((∑ v, r v) * ‖z‖ + 9 * (k:ℝ)) * (D * q^k * charSum r k) ≤
        (q * (∑ v, r v)) * (D * q^k * charSum r k) :=
      mul_le_mul_of_nonneg_right (by linarith [mul_comm ‖z‖ (∑ v, r v)]) hX
    have h4 : D * q^k * q * ((∑ v, r v) * charSum r k) ≤
        D * q^k * q * (((k:ℝ)+1) * charSum r (k+1)) :=
      mul_le_mul_of_nonneg_left hlow (mul_nonneg hDq hq0.le)
    -- total step ingredients
    have hT := total_le hr hw hr1 hd k
    have g1 : (∑ v, r v) * ‖err r w z k‖ ≤ (∑ v, r v) * (D * q^k * charSum r k) :=
      mul_le_mul_of_nonneg_left ihE hM0
    have g2 : D * ‖z‖^k * ((k:ℝ)+1) * charSum r (k+1) ≤
        D * q^k * ((k:ℝ)+1) * charSum r (k+1) :=
      mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hzk hD) hk1.le) hRk1
    have g3 : 8 * (k:ℝ) ≤ 2 * (∑ v, r v) := by linarith
    have g4 : 8 * (k:ℝ) * (D * q^k * charSum r k) ≤
        2 * (∑ v, r v) * (D * q^k * charSum r k) :=
      mul_le_mul_of_nonneg_right g3 hX
    have g5 : D * q^k * ((∑ v, r v) * charSum r k) ≤
        D * q^k * (((k:ℝ)+1) * charSum r (k+1)) :=
      mul_le_mul_of_nonneg_left hlow hDq
    have g6 : 4 * (D * q^k * ((k:ℝ)+1) * charSum r (k+1)) ≤
        8 * q * (D * q^k * ((k:ℝ)+1) * charSum r (k+1)) :=
      mul_le_mul_of_nonneg_right (by linarith) hY
    rw [pow_succ q k]
    refine ⟨?_, ?_⟩
    · by_contra hcon
      replace hcon := not_le.mp hcon
      have hlt := mul_lt_mul_of_pos_left hcon hk1
      linarith only [hE, h1, h2, h3, h4, ihT, hlt]
    · push_cast
      linarith only [hT, g1, g2, g4, g5, g6, ihT]

end

end FixedRank.WeightedCycles

