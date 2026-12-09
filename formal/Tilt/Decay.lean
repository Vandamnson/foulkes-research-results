import Tilt.Condition
import Tilt.Window
import Tilt.Odds

/-! A finite form of the estimate away from the central arc in
growing-tails, §5. L is the rounded-down scale, so the exponent
involves min(a,L). This also treats θ = 0. -/
namespace FixedRank.Tilt
open Real

theorem decay {a b L : ℕ} {θ φ η : ℝ} (ha : 0 < a) (hab : a ≤ b)
    (hL : 2 ≤ L) (hb : L ≤ b) (ht : 0 ≤ θ) (hl : θ*(L:ℝ) ≤ 1)
    (hcut : b = L ∨ 1 ≤ θ * ((L:ℝ)+1))
    (hη : 0 < η) (hπ : 2*η ≤ π) (hsize : 3*η ≤ (L:ℝ)*|φ|) (hφ : |φ| ≤ π) :
    ‖G (point (exp (-θ)) φ) a b‖ ≤ (((a+b:ℕ):ℝ)+1) * realG (exp (-θ)) a b *
      exp (-((min a L:ℕ) * exp (-2) * (1-cos η) / 96)) := by
  let ρ := exp (-θ)
  have hp : 0 < ρ := exp_pos _
  have hu : ρ ≤ 1 := exp_le_one_iff.mpr (neg_nonpos.mpr ht)
  apply gaussian_bound hp hu ha
  intro α _
  let c := (min a L:ℕ) * exp (-2) / (12*(L:ℝ))
  have hc : 0 ≤ c := by unfold c; positivity
  let p (i : ℕ) := prob (tilt ρ a b * ρ^(i+1))
  have hp' (i : ℕ) : 0 ≤ p i ∧ p i ≤ 1 :=
    prob_mem (mul_pos (tilt_pos hp ha b) (pow_pos hp _)).le
  have he : (min a L:ℕ) * exp (-2) * (1-cos η) / 96 =
      c * L * (1-cos η) / 8 := by
    have hLp : (0:ℝ) < L := by exact_mod_cast (show 0 < L by omega)
    unfold c
    field_simp
    ring
  rw [he]
  exact weighted_deficit hL hη hπ hsize hφ hc
    (show a-1 + L ≤ a+b by omega) p hp' (window_variance ha hab hL ht hl hcut) α

end FixedRank.Tilt
