import Coupling.External
import Coupling.Transverse
import RareCells.Geometry

/-! Pointwise control of the effect of the count angle and of any unmarked
angles on the full marked part of an ordinary monomial alphabet. -/
namespace FixedRank.Coupling
open Finset RareCells Extraction Concentration
noncomputable section
variable {n d g r : ℕ}

theorem marked_mass_le_total (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ)) :
    markedMass g z x (univ.map e) ≤ ∑ j, (ω j : ℝ) := by
  let R := univ.map e
  let F := fun v : Letters d g => (rareDegree R v : ℝ)*geomMean z x v
  have hall : (∑ v, F v) = ∑ j, (ω j : ℝ) := by
    change (∑ v : Letters d g, (rareDegree (univ.map e) v : ℝ)*geomMean z x v) = _
    rw [degree_sum, sum_map]
    exact sum_congr rfl fun j _ => hω j
  refine le_trans (b := ∑ v ∈ markedLetters g R, F v) ?_ (le_trans ?_ hall.le)
  · change (∑ v ∈ markedLetters g R, geomMean z x v) ≤ ∑ v ∈ markedLetters g R, F v
    refine sum_le_sum fun v hv => ?_
    have hh : 1 ≤ rareDegree R v := (mem_filter.mp hv).2
    exact le_mul_of_one_le_left (geomMean_nonneg hz hz' hx v) (by exact_mod_cast hh)
  · exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun v _ _ =>
      mul_nonneg (Nat.cast_nonneg _) (geomMean_nonneg hz hz' hx v)

theorem scale_nonneg (g : ℕ) {y : ℝ} (hy : 0 ≤ y) : 0 ≤ transverseScale g y := by
  unfold transverseScale
  split_ifs with h
  · exact le_min (Nat.cast_nonneg _) (div_nonneg hy (sub_nonneg.mpr h.le))
  · exact Nat.cast_nonneg _

theorem central_marked_error (e : Fin n ↪ Fin (d+1)) (l : Fin r → Fin (d+1))
    (hl : ∀ j, l j ∉ univ.map e) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ))
    (t : ℝ) (φ : Fin r → ℝ) (b : Letters d g → ℂ)
    (hb : ∀ v ∈ markedLetters g (univ.map e), ‖b v‖ ≤ 1) :
    ‖(∏ v ∈ markedLetters g (univ.map e), rarePhi (geomMean z x v)
          (Complex.exp (Complex.I * (t : ℂ)) * phase φ (fun j => occ v (l j)) * b v)) -
        ∏ v ∈ markedLetters g (univ.map e), rarePhi (geomMean z x v) (b v)‖ ≤
      (∑ j, (ω j : ℝ)) * (|t| + ∑ j, transverseScale g (x (l j)) * |φ j|) := by
  let R := univ.map e
  let W := ∑ j, (ω j : ℝ)
  have hM := marked_mass_le_total e hz hz' hx ω hω
  apply (external_product_error (markedLetters g R) (geomMean z x)
    (fun v j => occ v (l j)) t φ b (fun i _ => geomMean_nonneg hz hz' hx i) hb).trans
  change markedMass g z x R * |t| + ∑ j, transverseMoment g z x R (l j) * |φ j| ≤ _
  rw [mul_add, mul_sum]
  apply add_le_add (mul_le_mul_of_nonneg_right hM (abs_nonneg _))
  refine sum_le_sum fun j _ => ?_
  have h := (transverse_effective g R (hl j) hz hz' hx).trans
    (mul_le_mul_of_nonneg_left hM (scale_nonneg g (hx (l j)).1))
  calc
    _ ≤ (transverseScale g (x (l j)) * W) * |φ j| := mul_le_mul_of_nonneg_right h (abs_nonneg _)
    _ = _ := by change _ = W * _; ring

end
end FixedRank.Coupling
