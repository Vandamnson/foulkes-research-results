import RareCells.Geometry
import RareCells.SingleMass
import RareCells.Witness

/-! Actual saddle radii. For a rare coordinate `j`, the coordinate mean splits into
the geometric means of singleton cells plus the composite coordinate mean. On a
singleton cell the geometric mean exceeds the parameter by at most `x j` times
the mean. Together with the composite bound this gives the radius approximation. -/

namespace FixedRank.RareCells
open Finset Concentration
noncomputable section
variable {d g n : ℕ}

/-- A single coordinate count is bounded by the rare degree. -/
theorem rate_occ_le_degree {R : Finset (Fin (d+1))} {j : Fin (d+1)} (hj : j ∈ R)
    (v : Letters d g) : occ v j ≤ rareDegree R v := by
  unfold rareDegree
  exact single_le_sum (fun i _ => Nat.zero_le (occ v i)) hj

/-- Exact split of a rare coordinate mean into singleton and composite parts. -/
theorem split_single {R : Finset (Fin (d+1))} {j : Fin (d+1)} (hj : j ∈ R)
    (f : Letters d g → ℝ) :
    (∑ v : Letters d g, (occ v j : ℝ) * f v) =
      (∑ v ∈ singleIndex g R j, f v) +
        ∑ v : Letters d g with 2 ≤ rareDegree R v, (occ v j : ℝ) * f v := by
  rw [singleIndex, sum_filter, sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun v _ => ?_
  have hle : occ v j ≤ rareDegree R v := rate_occ_le_degree hj v
  by_cases hB : 2 ≤ rareDegree R v
  · have hA : ¬(rareDegree R v = 1 ∧ 0 < occ v j) := fun h => by
      have := h.1
      omega
    rw [ite_eq_right hA, ite_eq_left hB, zero_add]
  · rw [ite_eq_right hB, add_zero]
    by_cases h0 : occ v j = 0
    · have hA : ¬(rareDegree R v = 1 ∧ 0 < occ v j) := fun h => by
        have := h.2
        omega
      rw [ite_eq_right hA, h0, Nat.cast_zero, zero_mul]
    · have hA : rareDegree R v = 1 ∧ 0 < occ v j := ⟨by omega, by omega⟩
      have h1 : occ v j = 1 := by omega
      rw [ite_eq_left hA, h1, Nat.cast_one, one_mul]

/-- The geometric mean minus the parameter equals parameter times mean. -/
theorem rate_mean_sub_param {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (v : Letters d g) :
    geomMean z x v - param z x v = param z x v * geomMean z x v := by
  have h1 := (param_bounds hz hz' hx v).2
  have hne : 1 - param z x v ≠ 0 := (sub_pos.mpr h1).ne'
  have hm : geomMean z x v * (1 - param z x v) = param z x v := by
    rw [geomMean, div_mul_cancel₀ _ hne]
  linear_combination hm

/-- On a cell containing coordinate `j`, the gap between mean and parameter is
nonnegative and at most `x j` times the mean. -/
theorem rate_single_gap {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) {j : Fin (d+1)} {v : Letters d g} (hv : 0 < occ v j) :
    0 ≤ geomMean z x v - param z x v ∧
      geomMean z x v - param z x v ≤ x j * geomMean z x v := by
  have hp := param_bounds hz hz' hx v
  have hd := param_bounds hz hz' hx (drop j v)
  have hm := geomMean_nonneg hz hz' hx v
  have hpj : param z x v ≤ x j := by
    rw [param_drop z x hv]
    exact mul_le_of_le_one_right (hx j).1 hd.2.le
  rw [rate_mean_sub_param hz hz' hx v]
  exact ⟨mul_nonneg hp.1 hm, mul_le_mul_of_nonneg_right hpj hm⟩

/-- Summed singleton gap: singleton means versus `x j` times the base mass. -/
theorem rate_single_mean_gap (R : Finset (Fin (d+1))) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) {j : Fin (d+1)} (hj : j ∈ R) :
    0 ≤ (∑ v ∈ singleIndex g R j, geomMean z x v) - x j * baseMass g z x R ∧
      (∑ v ∈ singleIndex g R j, geomMean z x v) - x j * baseMass g z x R ≤
        x j * ∑ v ∈ singleIndex g R j, geomMean z x v := by
  rw [← single_mass_eq_base g z x R hj, ← sum_sub_distrib, mul_sum]
  have hcell : ∀ v ∈ singleIndex g R j, 0 < occ v j := fun v hv => (mem_filter.mp hv).2.2
  exact ⟨sum_nonneg fun v hv => (rate_single_gap hz hz' hx (hcell v hv)).1,
    sum_le_sum fun v hv => (rate_single_gap hz hz' hx (hcell v hv)).2⟩

/-- The degree-weighted mean over an embedded coordinate set is the total of the
calibrated means. -/
theorem rate_marked_total (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ}
    (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ)) :
    (∑ v : Letters d g, (rareDegree (univ.map e) v : ℝ) * geomMean z x v) =
      ∑ i, (ω i : ℝ) := by
  rw [degree_sum, sum_map]
  exact sum_congr rfl fun i _ => hω i

/-- Pure real arithmetic assembling the radius approximation. -/
theorem rate_gap_abs_le {B xJ S C w W X : ℝ} (hsplit : w = S + C) (hg0 : 0 ≤ S - xJ * B)
    (hg1 : S - xJ * B ≤ xJ * S) (hC0 : 0 ≤ C) (hC : C ≤ 2 * xJ * W) (hwW : w ≤ W)
    (hxJ0 : 0 ≤ xJ) (hxJ : xJ ≤ X) (hW0 : 0 ≤ W) :
    |B * xJ - w| ≤ 3 * X * W := by
  have hS : S ≤ W := by linarith
  have h1 : xJ * S ≤ xJ * W := mul_le_mul_of_nonneg_left hS hxJ0
  have h2 : xJ * W ≤ X * W := mul_le_mul_of_nonneg_right hxJ hW0
  have h3 : 0 ≤ X * W := mul_nonneg (hxJ0.trans hxJ) hW0
  have hc : xJ * B = B * xJ := mul_comm xJ B
  have e2 : 2 * xJ * W = 2 * (xJ * W) := mul_assoc 2 xJ W
  have e3 : 3 * X * W = 3 * (X * W) := mul_assoc 3 X W
  rw [abs_le]
  constructor <;> linarith

/-- Radius approximation for the actual saddle: the base mass times a rare radius
approximates the calibrated mean, with error controlled by the total rare radius
times the total calibrated mean. -/
theorem radius_approx (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ))
    (j : Fin n) :
    |baseMass g z x (univ.map e) * x (e j) - (ω j : ℝ)| ≤
      3 * (∑ i, x (e i)) * (∑ i, (ω i : ℝ)) := by
  have hJ : e j ∈ univ.map e := mem_map_of_mem e (mem_univ j)
  have hωj : (∑ v : Letters d g, (occ v (e j) : ℝ) * geomMean z x v) = (ω j : ℝ) := hω j
  have hsplit := split_single (g := g) hJ (geomMean z x)
  have hgap := rate_single_mean_gap (g := g) (univ.map e) hz hz' hx hJ
  have hC : (∑ v : Letters d g with 2 ≤ rareDegree (univ.map e) v,
      (occ v (e j) : ℝ) * geomMean z x v) ≤ 2 * x (e j) * ∑ i, (ω i : ℝ) :=
    (composite_coordinate (g := g) (univ.map e) hz hz' hx (e j) hJ).trans_eq
      (congrArg (fun t => 2 * x (e j) * t) (rate_marked_total e ω hω))
  have hC0 : 0 ≤ (∑ v : Letters d g with 2 ≤ rareDegree (univ.map e) v,
      (occ v (e j) : ℝ) * geomMean z x v) :=
    sum_nonneg fun v _ => mul_nonneg (Nat.cast_nonneg _) (geomMean_nonneg hz hz' hx v)
  have hωW : (ω j : ℝ) ≤ ∑ i, (ω i : ℝ) :=
    single_le_sum (fun i _ => Nat.cast_nonneg (ω i)) (mem_univ j)
  have hxJ : x (e j) ≤ ∑ i, x (e i) :=
    single_le_sum (fun i _ => (hx (e i)).1) (mem_univ j)
  have hW0 : 0 ≤ ∑ i, (ω i : ℝ) := sum_nonneg fun i _ => Nat.cast_nonneg (ω i)
  exact rate_gap_abs_le (hωj.symm.trans hsplit) hgap.1 hgap.2 hC0 hC hωW (hx (e j)).1 hxJ hW0

end
end FixedRank.RareCells

