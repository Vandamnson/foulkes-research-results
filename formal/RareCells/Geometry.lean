import RareCells.Composite
import RareCells.Moments

/-! Specialize the abstract rare-coordinate moments to the actual plethysm
monomials. Deleting a marked occurrence bounds the geometric mean, even when
the count fugacity approaches one. -/
namespace FixedRank.RareCells
open Finset Concentration
noncomputable section
variable {d g n : ℕ}

def monomialLabels (e : Fin n ↪ Fin (d+1)) (v : Letters d g) (j : Fin n) : ℕ :=
  occ v (e j)

theorem monomial_degree (e : Fin n ↪ Fin (d+1)) (v : Letters d g) :
    rareDegree (univ.map e) v = cellDegree (monomialLabels e) v :=
  sum_map univ e (occ v)

theorem composite_moment_le (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    compositeMoment (monomialLabels (g := g) e) (geomMean z x) ≤
      2 * (∑ j, x (e j)) * markedMoment (monomialLabels (g := g) e) (geomMean z x) := by
  simpa only [compositeMoment, compositeCells, markedMoment, monomial_degree, sum_map] using
    composite_mass_le g (univ.map e) hz hz' hx

theorem composite_calibrated (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ)) :
    compositeMoment (monomialLabels (g := g) e) (geomMean z x) ≤
      2 * (∑ j, x (e j)) * (∑ j, (ω j : ℝ)) := by
  have hmoment : markedMoment (monomialLabels (g := g) e) (geomMean z x) = ∑ j, (ω j : ℝ) :=
    (moment_sum _ _).trans (sum_congr rfl fun j _ => hω j)
  rw [← hmoment]
  exact composite_moment_le e hz hz' hx

theorem marked_mean_le (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1)
    (hsmall : (∑ j, x (e j)) ≤ 1/2) {v : Letters d g} (hv : v ∈ markedCells (monomialLabels e)) :
    geomMean z x v ≤ 2 * ∑ j, x (e j) := by
  have hsum : 0 < ∑ j, occ v (e j) := (mem_filter.mp hv).2
  have hsome : ∃ j, 0 < occ v (e j) := by
    by_contra h
    have hzero : (∑ j, occ v (e j)) = 0 := sum_eq_zero fun j _ =>
      Nat.eq_zero_of_not_pos (fun hj => h ⟨j, hj⟩)
    omega
  obtain ⟨j, hj⟩ := hsome
  have hw : param z x v ≤ ∑ k, x (e k) := by
    calc
      _ = x (e j) * param z x (drop (e j) v) := param_drop z x hj
      _ ≤ x (e j) := mul_le_of_le_one_right (hx (e j)).1 (param_bounds hz hz' hx _).2.le
      _ ≤ _ := single_le_sum (fun k _ => (hx (e k)).1) (mem_univ j)
  have hpos := (param_bounds hz hz' hx v).2
  have hden : (1/2 : ℝ) ≤ 1 - param z x v := by linarith only [hw, hsmall]
  have hnn : 0 ≤ ∑ j, x (e j) := sum_nonneg fun j _ => (hx _).1
  unfold geomMean
  apply (div_le_iff₀ (sub_pos.mpr hpos)).mpr
  calc
    _ ≤ ∑ k, x (e k) := hw
    _ = (2 * ∑ k, x (e k)) * (1/2) := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_left hden (mul_nonneg (by norm_num) hnn)

end
end FixedRank.RareCells
