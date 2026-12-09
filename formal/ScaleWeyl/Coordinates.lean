import ScaleWeyl.Roots
import EdgeError.Interpolation

namespace FixedRank.ScaleWeyl
open ScaleBox EdgeError
noncomputable section

def polynomial (a : ℕ) (J : ℝ) (ψ : Fin 3 → ℝ) :=
  poly (Real.sqrt a*ψ 0) (a*Real.sqrt a*ψ 1) (J*Real.sqrt a*ψ 2)

def damping (a : ℕ) (J c : ℝ) (ψ : Fin 3 → ℝ) :=
  Real.exp (-c*a*energy a J (ψ 0) (ψ 1) (ψ 2))

theorem coords {a : ℕ} {J : ℝ} (hJ : 0 ≤ J) (ψ : Fin 3 → ℝ) :
    let P := polynomial a J ψ
    1 ≤ P ∧ (a:ℝ)^3 * (ψ 1)^2 ≤ P ∧
    Real.sqrt a * span a J (ψ 0) (ψ 1) (ψ 2) ≤ 3*P := by
  obtain ⟨hp,hr,hs⟩ := basic (Real.sqrt a*ψ 0) (a*Real.sqrt a*ψ 1) (J*Real.sqrt a*ψ 2)
  refine ⟨hp,?_,?_⟩
  · refine le_trans (le_of_eq ?_) hr
    rw [mul_pow,mul_pow,Real.sq_sqrt (Nat.cast_nonneg a)]
    ring
  · simp only [abs_mul,abs_of_nonneg hJ,abs_of_nonneg (Real.sqrt_nonneg _),Nat.abs_cast] at hs
    unfold span
    exact le_trans (le_of_eq (by ring)) hs

theorem tilt_error {a : ℕ} {J η κ : ℝ} (hJ : 0 ≤ J) (hJa : J ≤ 2*a) (hk : 0 < κ)
    (hs : 6 ≤ η*κ*Real.sqrt a) (ψ : Fin 3 → ℝ) :
    J*(|ψ 1|+|ψ 2|)/κ ≤ η*polynomial a J ψ := by
  have hh : J*(|ψ 1|+|ψ 2|) ≤ 2*span a J (ψ 0) (ψ 1) (ψ 2) := by
    unfold span
    linarith only [mul_le_mul_of_nonneg_right hJa (abs_nonneg (ψ 1)),
      mul_nonneg hJ (abs_nonneg (ψ 2)),abs_nonneg (ψ 0)]
  have hp := coords (a:=a) hJ ψ
  have ha : 0 < Real.sqrt a := by
    by_contra! hn
    rw [le_antisymm hn (Real.sqrt_nonneg _),mul_zero] at hs
    norm_num at hs
  rw [div_le_iff₀ hk]
  apply le_of_mul_le_mul_left _ ha
  linarith only [mul_le_mul_of_nonneg_left hh ha.le,hp.2.2,
    mul_le_mul_of_nonneg_right hs (zero_le_one.trans hp.1)]

theorem gaussian_error {a : ℕ} (ha : 1 ≤ a) {J K η : ℝ} (hJ : 0 ≤ J) (hk : 0 < K)
    (hs : 108*(86352*K) ≤ η^2*Real.sqrt a) (ψ : Fin 3 → ℝ) :
    2*(86352*K*((a:ℝ)+1)*span a J (ψ 0) (ψ 1) (ψ 2)^3) ≤ η^2 * polynomial a J ψ^3 := by
  have ha1 : 1 ≤ (a:ℝ) := by exact_mod_cast ha
  have ha0 := zero_lt_one.trans_le ha1
  have hd := span_nonneg a hJ (ψ 0) (ψ 1) (ψ 2)
  obtain ⟨hp,_,hu⟩ := coords (a:=a) hJ ψ
  have hh := pow_le_pow_left₀ (mul_nonneg (Real.sqrt_nonneg _) hd) hu 3
  rw [mul_pow,pow_succ (Real.sqrt _) 2,Real.sq_sqrt ha0.le] at hh
  apply le_of_mul_le_mul_right _ (Real.sqrt_pos.mpr ha0)
  linarith only [mul_le_mul_of_nonneg_right (show (a:ℝ)+1 ≤ 2*a by linarith)
    (mul_nonneg (mul_nonneg hk.le (pow_nonneg hd 3)) (Real.sqrt_nonneg a)),
    mul_le_mul_of_nonneg_left hh hk.le,
    mul_le_mul_of_nonneg_right hs (pow_nonneg (zero_le_one.trans hp) 3)]

end
end FixedRank.ScaleWeyl
