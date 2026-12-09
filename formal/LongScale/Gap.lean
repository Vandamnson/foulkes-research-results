import ScaleBox.Gap
import ScaleWeyl.Control

namespace FixedRank.LongScale
open ScaleWeyl CompactEdge Tilt
noncomputable section

theorem slope {a : ℕ} {ε K κ z : ℝ} {x : Fin 3 → ℝ} (H : Control a ε K κ z x)
    (ha : 1 ≤ a) (hK : 0 < K) {m r s : ℝ}
    (hm : tri a (weight z (x 1) (x 2)) = m)
    (hi : tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = r)
    (hj : tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = s)
    (hgap : (a:ℝ)^2 ≤ (a:ℝ)*m-s-2*r) : 1/(8*K) ≤ (1-x 1)*a := by
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hh := hgap.trans (ScaleBox.gap ha H.hz H.hz2 (H.hx 1).1 (H.hx 1).2
    (H.hx 2).1.le (H.hx 2).2 H.hk hm hi hj)
  rw [div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ (by positivity : 0 < (a:ℝ)^2)
  linarith only [hh]

theorem narrow {z J K D : ℝ} (hj : 0 < J) (hk : z*J ≤ K)
    (hl : K/Real.exp (-(D+1)) ≤ J) : z ≤ Real.exp (-(D+1)) := by
  apply le_of_mul_le_mul_right _ hj
  exact hk.trans (by rw [mul_comm]; exact (div_le_iff₀ (Real.exp_pos _)).mp hl)

end
end FixedRank.LongScale
