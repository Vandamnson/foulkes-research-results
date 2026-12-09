import EdgeOrdinary.Roots
import EdgeTransfer.Continuous

/-! At the ordinary calibration, all of the linear phase is removed. -/
namespace FixedRank.EdgeOrdinary
open EdgeWall CompactEdge EdgeNormal Conditioned Shells Extraction
noncomputable section

def centeredProduct (a : ℕ) (z : ℝ) (x ψ : Fin 3 → ℝ) :=
  wave (-linear a z (x 1) (x 2) (ψ 0) (ψ 1) (ψ 2)) *
    joint a z x (Fin.cons 0 (Fin.tail ψ)) (ψ 0)

theorem ordinary {a b : ℕ} (l : Shape 2) (z : ℝ) (x ψ : Fin 3 → ℝ)
    (hx0 : x 0 = 1) (hb : tri a (weight z (x 1) (x 2)) = b)
    (hi : tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1)
    (hj : tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2) :
    corrected a b l z x {1} ψ = centeredProduct a z x ψ *
      roots (x 1) (x 2) (ψ 1) (ψ 2) := by
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  have hφ : φ 0 = 0 := rfl
  have hc : correction {1} l φ = 1 := by simp [correction,shiftMode,shift]
  have he : countWave b (ψ 0) * (phase φ l)⁻¹ =
      wave (-linear a z (x 1) (x 2) (ψ 0) (φ 1) (φ 2)) := by
    rw [linear_eq,hb,hi,hj,phase,Fin.prod_univ_three,hφ,Complex.ofReal_zero,mul_zero,
      Complex.exp_zero,one_pow,one_mul,← Complex.exp_nat_mul,← Complex.exp_nat_mul,
      ← Complex.exp_add,← Complex.exp_neg,countWave,wave,← Complex.exp_add]
    apply congrArg Complex.exp
    push_cast
    ring
  change joint a z x φ (ψ 0) * countWave b (ψ 0) * Coupling.weylFactor x φ *
    (phase φ l)⁻¹ * correction {1} l φ = _
  rw [hc,mul_one,mul_right_comm _ (Coupling.weylFactor x φ),mul_assoc _ (countWave b (ψ 0)),
    he,weyl x φ hx0 hφ,mul_comm (joint a z x φ (ψ 0))]
  rfl

theorem base_bounds {q t r : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 ≤ t)
    (htr : t/q ≤ r) (hr : r < 1) :
    (1-q)*(1-r)^2 ≤ base q t ∧ base q t ≤ 1-q := by
  have htq : t ≤ q := (div_le_one hq).mp (htr.trans hr.le)
  have hrt : t ≤ r := ((le_div_iff₀ hq).mpr (mul_le_of_le_one_right ht hq1)).trans htr
  have h0 := sub_nonneg.mpr hq1
  have h1 := sub_nonneg.mpr hr.le
  have h2 := sub_nonneg.mpr (htq.trans hq1)
  unfold base
  rw [sq,← mul_assoc]
  constructor
  · exact mul_le_mul (mul_le_mul_of_nonneg_left (sub_le_sub_left hrt 1) h0)
      (sub_le_sub_left htr 1) h1 (mul_nonneg h0 h2)
  · exact (mul_le_of_le_one_right (mul_nonneg h0 h2) (sub_le_self _ (div_nonneg ht hq.le))).trans
      (mul_le_of_le_one_right h0 (sub_le_self _ ht))

end
end FixedRank.EdgeOrdinary
