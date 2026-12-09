import EdgeTarget.Threshold
import TiltBridge.Test
import RealBox.Lower
import EdgeError.Average

namespace FixedRank.EdgeTarget
open EdgeWall CompactEdge Shells
noncomputable section

theorem grouped {ε ρ κ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1)
    (hk : 0 < κ) (hk1 : κ ≤ 1) (D : ℝ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → (1+κ)*a ≤ (b:ℝ) → ∀ l : Shape 2, IsShape a b l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    width l ^ 2 ≤ D*(a:ℝ)^3 → Compare a b l := by
  obtain ⟨c,hc,A,hA⟩ := TiltBridge.target_test hr hr1 hε hk hk1
  obtain ⟨B,hB,N,hN⟩ := RealBox.lower hε hr hr1 D
  have hp : 0 < B/2 := by positivity
  obtain ⟨P,hP⟩ := threshold hc hp 6
  obtain ⟨M,hM⟩ := EdgeError.discrepancy hε hr hr1 hp
  refine ⟨A+N+P+M+1,?_⟩
  intro a b ha hb l hl z x hz hzr hx0 hx1 hx ht hq hzt hm hi hj hD
  have ha' : (1:ℝ) ≤ a := by exact_mod_cast (by omega : 1 ≤ a)
  have ha0 := zero_lt_one.trans_le ha'
  have hlw := width_ge l hl.1
  apply hA a b (by omega) hb l hl z x hz (hzr.trans_lt hr1) hx hx0 ht hq hzt
    swaps swaps_nonempty (swaps_fix (hx0.trans hx1.symm))
  exact grouped_scalar hB (by positivity : 0 < (a:ℝ)^6) hlw
    (by simpa using Real.sqrt_le_sqrt ha') (hP a (by omega))
    (hN a (by omega) z (x 2) (width l) hz hzr (hx 2).1 ht hzt hlw hD)
    (hM (a:=a) (b:=b) (by omega) l hl.1 z x hz hzr hx0 hx1 hx ht hq hzt hm hi hj)

end
end FixedRank.EdgeTarget
