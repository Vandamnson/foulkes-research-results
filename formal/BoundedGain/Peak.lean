import EdgeTarget.Grouped
import WideEdge.Data
import Conditioned.Integral

namespace FixedRank.BoundedGain
open Finset CompactEdge EdgeWall Shells Conditioned Extraction
noncomputable section

theorem peak {ε ρ δ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1) (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → ∀ l : Shape 2, IsShape b a l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    width l ^ 2 ≤ 4*(a:ℝ)^3 →
      Real.exp (-δ*a) ≤ prefactor a z x * z^b * ((x 2)^(l 2) * (coeff b a l:ℝ)) := by
  obtain ⟨B,hB,N,hN⟩ := RealBox.lower hε hr hr1 4
  have hp : 0 < B/2 := by positivity
  obtain ⟨P,hP⟩ := EdgeTarget.threshold hδ hp 6
  obtain ⟨M,hM⟩ := EdgeError.discrepancy hε hr hr1 hp
  refine ⟨N+P+M+1,?_⟩
  intro a b ha l hl z x hz hzr hx0 hx1 hx ht hq hzt hm hi hj hD
  have ha' : (1:ℝ) ≤ a := by exact_mod_cast (by omega : 1 ≤ a)
  have ha0 := zero_lt_one.trans_le ha'
  have hlw := width_ge l hl.1
  have h1 := hzr.trans_lt hr1
  have hav : Real.exp (-δ*a) ≤ (average 3 (corrected a b l z x swaps)).re := by
    exact EdgeTarget.grouped_scalar hB (by positivity : 0 < (a:ℝ)^6) hlw
      (by simpa using Real.sqrt_le_sqrt ha') (hP a (by omega))
      (hN a (by omega) z (x 2) (width l) hz hzr (hx 2).1 ht hzt hlw hD)
      (hM (a:=a) (b:=b) (by omega) l hl.1 z x hz hzr hx0 hx1 hx ht hq hzt hm hi hj)
  have hint : Real.exp (-δ*a) ≤ (integral b a l z x).re := by
    rw [← joint_correction hl hz h1 hx swaps swaps_nonempty (swaps_fix (hx0.trans hx1.symm))]
    exact hav
  have hmon : mon x l = x 2^(l 2) := by
    change (∏ i : Fin 3, x i ^ l i) = _
    rw [Fin.prod_univ_three,hx0,hx1,one_pow,one_pow,one_mul,one_mul]
  rw [joint_integral hl hz h1 hx,hmon,← Complex.ofReal_intCast,← Complex.ofReal_mul,
    ← Complex.ofReal_mul,Complex.ofReal_re] at hint
  exact hint

end
end FixedRank.BoundedGain
