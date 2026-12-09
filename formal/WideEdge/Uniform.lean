import CompactEdge.Means
import WideEdge.Slopes
import WideEdge.Peak
import WideEdge.Transverse

/-! Uniform compactness at the dense three-row edge. No comparison of
the signed integrals is assumed. -/
namespace FixedRank.WideEdge
open Finset Margin CompactEdge
noncomputable section

theorem uniform {c C B : ℝ} (hB : 0 < B) (hc : 0 < c) (_Cpos : 0 < C) :
    ∃ ε ρ : ℝ, 0 < ε ∧ 0 < ρ ∧ ρ < 1 ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ B*a →
    ∀ z q t : ℝ, 0 < z → z < 1 → 0 < t → t ≤ q → q ≤ 1 →
      tri a (weight z q t) = b →
      c*(a:ℝ)^2 ≤ tri a (fun i j => (i:ℝ)*weight z q t i j) →
      c*(a:ℝ) ≤ tri a (fun i j => (j:ℝ)*weight z q t i j) →
      tri a (fun i j => (j:ℝ)*weight z q t i j) ≤ C*a →
      z ≤ ρ ∧ t ≤ ρ ∧ ε ≤ q^(a+1) ∧ ε ≤ z*t := by
  obtain ⟨L,hL⟩ := exists_nat_gt (C+1)
  let Z := 1/(1+2*(L:ℝ)^2)
  let Q := Real.exp (-(2*B)/c)
  have hZ : 0 < Z := by unfold Z; positivity
  have hQ : 0 < Q := Real.exp_pos _
  have hT : 0 < c/(c+B) := by positivity
  obtain ⟨ρ₁,h₁,h₁',N₁,hN₁⟩ := WideEdge.peak hB (B/c) (by positivity)
  obtain ⟨ρ₂,_,h₂',N₂,hN₂⟩ := WideEdge.transverse B (mul_pos hZ hQ)
  refine ⟨min Q (Z*(c/(c+B))),max ρ₁ ρ₂,lt_min hQ (mul_pos hZ hT),
    lt_of_lt_of_le h₁ (le_max_left _ _),max_lt h₁' h₂',N₁+N₂+L+1,?_⟩
  intro a b ha hab hb z q t hz hz1 ht htq hq1 hm hi hj hj'
  have ha0 : 0 < a := by omega
  have hq := ht.trans_le htq
  have ht1 := htq.trans hq1
  have hI := first_moment hz hz1 hq hq1 ht ht1 a
  have hJ := last_moment hz hz1 hq hq1 ht ht1 a
  rw [hm] at hI hJ
  have hqa := (mul_le_mul_of_nonneg_left hi (sub_nonneg.mpr hq1)).trans hI
  have hta := (mul_le_mul_of_nonneg_left hj (sub_nonneg.mpr ht1)).trans hJ
  have hzlow : Z ≤ z := by
    apply base_lower ha0 (by omega : L ≤ a+1) hz hz1 hq hq1 ht ht1
    · exact (Nat.cast_le.mpr hab : (a:ℝ) ≤ b).trans_eq hm.symm
    · rw [lines_last]
      exact hj'.trans (mul_le_mul_of_nonneg_right (by linarith only [hL]) (Nat.cast_nonneg a))
  have hqlow : Q ≤ q^(a+1) := WideEdge.power_lower_of_pos hc hq hq1 hqa hb ha0
  have hcount := hm.le.trans hb
  have htop := (cap_at_zero hz hz1 hq hq1 ht ht1 a).trans hcount
  refine ⟨(hN₁ a (by omega) z q hz hz1 hq hq1 (WideEdge.slope_upper ha0 hB hb hc hq hq1 hqa) htop).trans
    (le_max_left _ _),?_,(min_le_left _ _).trans hqlow,?_⟩
  · exact (hN₂ a (by omega) z q t hz hz1 hq hq1 ht ht1
      (mul_le_mul hzlow hqlow hQ.le hz.le) hcount).trans (le_max_right _ _)
  · exact (min_le_right _ _).trans
      (mul_le_mul hzlow (WideEdge.transverse_lower ha0 hB hb hc ht hta) hT.le hz.le)

end
end FixedRank.WideEdge
