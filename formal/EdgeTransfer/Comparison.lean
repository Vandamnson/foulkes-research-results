import EdgeTransfer.Integrate
import EdgeTransfer.Continuous
import EdgeWall.Demands

/-! For a grouped calibration, only a lower bound on the signed
average is needed. The perturbation is small uniformly in b-a. -/
namespace FixedRank.EdgeTransfer
open EdgeWall Shells Extraction CompactEdge Finset

theorem sufficient {ε ρ κ B : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1)
    (hk : 0 < κ) (hB : 0 < B) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ 2*a → ∀ l : Shape 2, IsShape a b l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) →
    B*width l*Real.sqrt a/(a:ℝ)^6 ≤ (average 3 (corrected a b l z x swaps)).re →
    Compare a b l := by
  obtain ⟨C,hC,h⟩ := weighted hε
  obtain ⟨K,hK,ht⟩ := Variation.sufficient hr hr1 hk
  let δ := 1-Real.exp (-κ)
  have hd : 0 < δ := sub_pos.mpr (Real.exp_lt_one_iff.mpr (neg_neg_of_pos hk))
  obtain ⟨N,hN⟩ := exists_nat_gt ((K*C/(δ*B))^2)
  refine ⟨N+2,?_⟩
  intro a b ha hab hb l hl z x hz hzr hx0 hx1 hx h2 hq hzt hm hi hj hsc hmain
  have ha0 : 0 < a := by omega
  have hL := zero_lt_one.trans_le (width_ge l hl.1)
  have hz1 := hzr.trans_lt hr1
  have hsq : K*C/(δ*B) < Real.sqrt a := by
    have hlt := hN.trans_le (show (N:ℝ) ≤ a by exact_mod_cast (show N ≤ a by omega))
    nlinarith only [hlt,Real.sq_sqrt (Nat.cast_nonneg a),Real.sqrt_nonneg (a:ℝ)]
  have hkc := (div_lt_iff₀ (by positivity : 0 < δ*B)).mp hsq
  refine ht a b hab z x hz hzr hx0 hx h2 hsc l hl swaps swaps_nonempty (swaps_fix (hx0.trans hx1.symm))
    (continuous_corrected a b l hz hz1 hx swaps) (continuous_both hab.le l hz hz1 hx hx0 swaps)
    (B*width l*Real.sqrt a/(a:ℝ)^6) (C*width l/(a:ℝ)^6) (by positivity) hmain
    (h (by omega) hb l hl.1 z x hz hz1 hx0 hx1 hx hq hzt hm hi hj K hK.le) ?_
  change K*(C*width l/(a:ℝ)^6) < δ*(B*width l*Real.sqrt a/(a:ℝ)^6)
  rw [← mul_div_assoc,← mul_div_assoc]
  apply div_lt_div_of_pos_right _ (by positivity)
  linarith only [mul_lt_mul_of_pos_right hkc hL]

end FixedRank.EdgeTransfer
