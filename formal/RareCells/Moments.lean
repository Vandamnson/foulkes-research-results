import RareCells.Labels
import Extraction.Sparse

/-! The discrepancy in the rates of singleton rare cells is exactly the
first moment lost by discarding cells with multiple rare occurrences. -/
namespace FixedRank.RareCells
open Finset Extraction
noncomputable section
variable {ι : Type*} {n : ℕ}

/-- The number of marked occurrences in the cell. -/
def cellDegree (b : ι → Fin n → ℕ) (i : ι) := ∑ j, b i j

def markedCells [Fintype ι] (b : ι → Fin n → ℕ) := univ.filter fun i => 0 < cellDegree b i

def unitCells [Fintype ι] (b : ι → Fin n → ℕ) := univ.filter fun i => cellDegree b i = 1

def compositeCells [Fintype ι] (b : ι → Fin n → ℕ) := univ.filter fun i => 2 ≤ cellDegree b i

def markedMoment [Fintype ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) :=
  ∑ i, (cellDegree b i : ℝ) * m i

def compositeMoment [Fintype ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) :=
  ∑ i ∈ compositeCells b, (cellDegree b i : ℝ) * m i

theorem moment_sum_on (S : Finset ι) (b : ι → Fin n → ℕ) (m : ι → ℝ) :
    (∑ i ∈ S, (cellDegree b i : ℝ) * m i) = ∑ j, ∑ i ∈ S, (b i j : ℝ) * m i := by
  simp only [cellDegree, Nat.cast_sum, sum_mul]
  exact sum_comm

theorem moment_sum [Fintype ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) :
    markedMoment b m = ∑ j, ∑ i, (b i j : ℝ) * m i := moment_sum_on univ b m

theorem unit_subset_marked [Fintype ι] (b : ι → Fin n → ℕ) : unitCells b ⊆ markedCells b := by
  intro i hi
  have hu : cellDegree b i = 1 := (mem_filter.mp hi).2
  exact mem_filter.mpr ⟨mem_univ _, by omega⟩

theorem marked_sdiff_unit [Fintype ι] [DecidableEq ι] (b : ι → Fin n → ℕ) : markedCells b \ unitCells b = compositeCells b := by
  ext i
  simp only [markedCells, unitCells, compositeCells, mem_sdiff, mem_filter, mem_univ, true_and]
  omega

private theorem split_moment [Fintype ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) (j : Fin n) :
    (∑ i, (b i j : ℝ) * m i) =
    (∑ i ∈ unitCells b, (b i j : ℝ) * m i) +
      ∑ i ∈ compositeCells b, (b i j : ℝ) * m i := by
  simp only [unitCells, compositeCells, sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  by_cases hu : cellDegree b i = 1
  · simp [hu]
  · by_cases hc : 2 ≤ cellDegree b i
    · simp [hu, hc]
    · have hb : b i j ≤ cellDegree b i :=
        single_le_sum (fun t _ => Nat.zero_le (b i t)) (mem_univ j)
      have hz : b i j = 0 := by omega
      simp [hu, hc, hz]

private theorem unit_rate [Fintype ι] (j₀ : Fin n) (b : ι → Fin n → ℕ) (m : ι → ℝ) (j : Fin n) :
    cellRate (unitCells b) m (fun i => pick j₀ (b i)) j =
      ∑ i ∈ unitCells b, (b i j : ℝ) * m i := by
  rw [cellRate, sum_filter]
  refine sum_congr rfl fun i hi => ?_
  have hdeg : (∑ k, b i k) = 1 := (mem_filter.mp hi).2
  have hunit := unit_occ j₀ (b i) hdeg j
  by_cases hj : pick j₀ (b i) = j
  · simp [hunit, hj]
  · simp [hunit, hj, Ne.symm hj]

/-- Exact first-moment calibration makes all omitted coordinate contributions
nonnegative, so the absolute discrepancies sum to the entire discarded first moment. -/
theorem rateDiscrepancy_units [Fintype ι] (j₀ : Fin n) (b : ι → Fin n → ℕ) (m : ι → ℝ)
    (ω : Fin n → ℕ) (hm : ∀ i, 0 ≤ m i)
    (hω : ∀ j, (∑ i, (b i j : ℝ) * m i) = (ω j : ℝ)) :
    rateDiscrepancy (unitCells b) m (fun i => pick j₀ (b i)) ω = compositeMoment b m := by
  unfold rateDiscrepancy
  calc
    _ = ∑ j, ∑ i ∈ compositeCells b, (b i j : ℝ) * m i := by
      refine sum_congr rfl fun j _ => ?_
      have hs := split_moment b m j
      rw [hω j, ← unit_rate j₀ b m j] at hs
      have hh : cellRate (unitCells b) m (fun i => pick j₀ (b i)) j - (ω j : ℝ) =
          -(∑ i ∈ compositeCells b, (b i j : ℝ) * m i) := by linarith only [hs]
      rw [hh, abs_neg, abs_of_nonneg (sum_nonneg fun i _ => mul_nonneg (Nat.cast_nonneg _) (hm i))]
    _ = _ := (moment_sum_on (compositeCells b) b m).symm

/-- Each discarded cell contributes at least twice its mean to the discarded
first moment. This absorbs the factor 2 in the phase deletion estimate. -/
theorem twice_discarded_mass_le [Fintype ι] [DecidableEq ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) (hm : ∀ i, 0 ≤ m i) :
    2 * (∑ i ∈ markedCells b \ unitCells b, m i) ≤ compositeMoment b m := by
  rw [marked_sdiff_unit, compositeMoment, mul_sum]
  apply sum_le_sum
  intro i hi
  have hd : 2 ≤ cellDegree b i := (mem_filter.mp hi).2
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast hd) (hm i)

theorem discarded_mass_le [Fintype ι] [DecidableEq ι] (b : ι → Fin n → ℕ) (m : ι → ℝ) (hm : ∀ i, 0 ≤ m i) :
    (∑ i ∈ markedCells b \ unitCells b, m i) ≤ compositeMoment b m := by
  rw [marked_sdiff_unit, compositeMoment]
  apply sum_le_sum
  intro i hi
  have hd : 2 ≤ cellDegree b i := (mem_filter.mp hi).2
  have he : (1 : ℝ) ≤ (cellDegree b i : ℝ) := by exact_mod_cast (show 1 ≤ cellDegree b i by omega)
  simpa only [one_mul] using mul_le_mul_of_nonneg_right he (hm i)

end
end FixedRank.RareCells
