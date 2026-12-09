import Conditioned.Cells

/-! Exact positive calibration for the letters occurring in the plethysm
character. All rows are included, even the first row, whose exponent is
reconstructed from the degree cap. -/

namespace FixedRank.Conditioned
open Concentration (Letters)
open Extraction RareCells
noncomputable section
variable {a d g : ℕ}

theorem exists_letter_radii (hg : 0 < g) (m : ℝ) (l : Fin (d+2) → ℝ)
    (hl : Antitone l) (hp : ∀ i, 0 < l i) (hs : (∑ i, l i) = m * (g : ℝ)) :
    ∃ (z : ℝ) (x : Fin (d+1) → ℝ), 0 < z ∧ z < 1 ∧ Antitone x ∧
      (∀ j, 0 < x j ∧ x j ≤ 1) ∧
      (∀ v : Letters d g, 0 < param z x v ∧ param z x v < 1) ∧
      (∑ v : Letters d g, geomMean z x v) = m ∧
      (∀ i, (∑ v : Letters d g, (expandLetter v i : ℝ) * geomMean z x v) = l i) ∧
      ∀ j, (∑ v : Letters d g, (occ v j : ℝ) * geomMean z x v) = l j.succ := by
  obtain ⟨z,y,hz,hz',hy0,hanti,hbound,hparam,hm,hrow⟩ :=
    Saddle.exists_positive_radii hg m l hl hp hs
  let x (j : Fin (d+1)) := y j.succ
  have hfull (i : Fin (d+2)) :
      (∑ v : Letters d g, (expandLetter v i : ℝ) * geomMean z x v) = l i := by
    refine Eq.trans ?_ (hrow i)
    apply Fintype.sum_equiv (cellEquiv d g)
    intro v
    rw [power_cellEquiv, mean_cellEquiv z y hy0 v]
  refine ⟨z, x, hz, hz', fun _ _ h => hanti (Fin.succ_le_succ_iff.mpr h),
    fun j => hbound j.succ, ?_, ?_, hfull, ?_⟩
  · intro v
    have h := hparam (cellEquiv d g v)
    rw [param_cellEquiv z y hy0 v] at h
    exact h
  · refine Eq.trans ?_ hm
    apply Fintype.sum_equiv (cellEquiv d g)
    intro v
    exact (mean_cellEquiv z y hy0 v).symm
  · intro j
    simpa only [expandLetter_succ, occ] using hfull j.succ

theorem exists_shape_radii (hg : 0 < g) {l : Shape (d+1)} (hl : IsShape a g l)
    (hp : ∀ i, 0 < l i) :
    ∃ (z : ℝ) (x : Fin (d+1) → ℝ), 0 < z ∧ z < 1 ∧ Antitone x ∧
      (∀ j, 0 < x j ∧ x j ≤ 1) ∧
      (∀ v : Letters d g, 0 < param z x v ∧ param z x v < 1) ∧
      (∑ v : Letters d g, geomMean z x v) = (a : ℝ) ∧
      (∀ i, (∑ v : Letters d g, (expandLetter v i : ℝ) * geomMean z x v) = (l i : ℝ)) ∧
      ∀ j, (∑ v : Letters d g, (occ v j : ℝ) * geomMean z x v) = (l j.succ : ℝ) := by
  apply exists_letter_radii hg (a : ℝ) (fun i => (l i : ℝ))
  · exact fun _ _ hij => Nat.cast_le.mpr (hl.1 hij)
  · exact fun i => Nat.cast_pos.mpr (hp i)
  · exact_mod_cast hl.2

end
end FixedRank.Conditioned
