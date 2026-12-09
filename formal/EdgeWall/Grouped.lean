import EdgeWall.Swap
import EdgeWall.SinePair

/-! An exact identity for the actual corrected integrand when the first
two means are averaged. No approximation of the row gap occurs here. -/
namespace FixedRank.EdgeWall
open CompactEdge EdgeNormal Conditioned Shells Extraction
noncomputable section

def transverse (t y w : ℝ) : ℂ :=
  (1 - (t:ℂ)*wave w) * (1 - (t:ℂ)*wave w/wave y)

theorem grouped_phase {a b : ℕ} (l : Shape 2) (z α : ℝ) (x φ : Fin 3 → ℝ)
    (hφ : φ 0 = 0)
    (hb : tri a (weight z (x 1) (x 2)) = b)
    (hi : tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2)
    (hj : tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2) :
    countWave b α * (phase φ l)⁻¹ =
    wave (-linear a z (x 1) (x 2) α (φ 1) (φ 2)) * wave ((width l - 1)*φ 1/2) := by
  rw [linear_eq,hb,hi,hj,phase,Fin.prod_univ_three,hφ,Complex.ofReal_zero,mul_zero,
    Complex.exp_zero,one_pow,one_mul,← Complex.exp_nat_mul,← Complex.exp_nat_mul,
    ← Complex.exp_add,← Complex.exp_neg,countWave,wave,wave,← Complex.exp_add,
    ← Complex.exp_add,width]
  apply congrArg Complex.exp
  push_cast
  ring

theorem grouped {a b : ℕ} (l : Shape 2) (z : ℝ) (x ψ : Fin 3 → ℝ)
    (hx0 : x 0 = 1) (hx1 : x 1 = 1)
    (hb : tri a (weight z (x 1) (x 2)) = b)
    (hi : tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2)
    (hj : tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2) :
    corrected a b l z x swaps ψ =
      (wave (-linear a z (x 1) (x 2) (ψ 0) (ψ 1) (ψ 2)) *
        joint a z x (Fin.cons 0 (Fin.tail ψ)) (ψ 0)) *
      ((2 * Real.sin (ψ 1 / 2) * Real.sin (width l * ψ 1 / 2) : ℝ) : ℂ) *
        transverse (x 2) (ψ 1) (ψ 2) := by
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  have hφ : φ 0 = 0 := rfl
  have h1 : φ 1 = ψ 1 := rfl
  have h2 : φ 2 = ψ 2 := rfl
  change joint a z x φ (ψ 0) * countWave b (ψ 0) * Coupling.weylFactor x φ *
    (phase φ l)⁻¹ * correction swaps l φ = _
  have hw := weyl_eq x φ hx0 hφ
  rw [hx1,Complex.ofReal_one,one_mul] at hw
  have hp := grouped_phase l z (ψ 0) x φ hφ hb hi hj
  rw [hw,correction_eq l φ hφ,← wave_identity,transverse,← h1,← h2]
  rw [mul_right_comm _ ((1 - wave (φ 1)) * (1 - (x 2:ℂ)*wave (φ 2)) *
    (1 - (x 2:ℂ)*wave (φ 2)/wave (φ 1))) _, mul_assoc _ (countWave b (ψ 0)), hp]
  dsimp only [φ]
  ac_rfl

end
end FixedRank.EdgeWall
