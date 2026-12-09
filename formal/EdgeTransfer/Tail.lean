import EdgeTransfer.Transverse
import EdgeWall.Quadratic

/-! Pointwise transfer from the Gaussian to the grouped torus integrand.
The full shifted gap is present in both the central and the tail estimates. -/
namespace FixedRank.EdgeTransfer
open EdgeWall EdgeNormal Conditioned Shells CompactEdge
noncomputable section

theorem global {a b : ℕ} (ha : 2 ≤ a) (l : Shape 2) (hl : Antitone l)
    {z : ℝ} {x : Fin 3 → ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hx0 : x 0 = 1) (hx1 : x 1 = 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    {ε : ℝ} (hε : 0 < ε) (hqA : ε ≤ x 1^(a+1)) (hzt : ε ≤ z*x 2)
    (hb : tri a (weight z (x 1) (x 2)) = b)
    (hi : tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2)
    (hj : tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2)
    (ψ : Fin 3 → ℝ) (hψ : ∀ i, |ψ i| ≤ Real.pi) :
    ‖corrected a b l z x swaps ψ‖ ≤
      Real.exp (-(ε^2/600000) * a * ((ψ 0)^2 + (ψ 2)^2 + min (((a:ℝ)*ψ 1)^2) 1)) *
        (width l * (ψ 1)^2/2) * 4 := by
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  have hφ : φ 0 = 0 := rfl
  have h1 : φ 1 = ψ 1 := rfl
  have h2 : φ 2 = ψ 2 := rfl
  have he := EdgeEnergy.joint_decay ha hz hz1 hx hx0 hε hqA hzt (hψ 0) hφ
    (by rw [h1]; exact hψ 1) (by rw [h2]; exact hψ 2)
  rw [h1,h2] at he
  have hl' := zero_le_one.trans (width_ge l hl)
  have ht := (transverse_bound (hx 2).1.le (hx 2).2 (ψ 1) (ψ 2)).1
  rw [grouped l z x ψ hx0 hx1 hb hi hj,norm_mul,norm_mul,norm_mul,wave_norm,one_mul,
    Complex.norm_real,Real.norm_eq_abs]
  exact mul_le_mul (mul_le_mul he (sin_pair_bound _ _ hl') (abs_nonneg _) (Real.exp_pos _).le)
    ht (norm_nonneg _) (by positivity)

end
end FixedRank.EdgeTransfer
