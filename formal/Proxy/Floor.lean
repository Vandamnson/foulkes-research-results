import Walls.Phase
import Extraction.GaussianBounds

/-! Factoring the Gaussian lower bound into the integer gap product
times a uniform scale depending only on the rank, tolerance and bound. -/
namespace FixedRank.Proxy
open Finset Walls Extraction

noncomputable def floorScale (n : ℕ) (t B : ℝ) : ℝ :=
  ∏ j : Fin n, ∏ _i ∈ Iio j, (Real.exp (-B) / t)

theorem floorScale_pos (n : ℕ) {t : ℝ} (ht : 0 < t) (B : ℝ) : 0 < floorScale n t B := by
  unfold floorScale
  exact prod_pos fun j _ => prod_pos fun i _ => div_pos (Real.exp_pos _) ht

private theorem filter_below_eq_Iio {n : ℕ} (j : Fin n) : univ.filter (· < j) = Iio j := by
  ext i
  simp

theorem gapScale_pos {n : ℕ} (l : Fin n → ℕ) (hl : Antitone l) : 0 < gaps (wallIndex l) := by
  rw [gaps_wallIndex l hl]
  refine prod_pos fun j _ => prod_pos fun i hi => Nat.cast_pos.mpr ?_
  have hv : i.val < j.val := (mem_filter.mp hi).2
  omega

theorem floor_factor {n : ℕ} (l : Fin n → ℕ) (hl : Antitone l) (t B : ℝ) :
    gaussianFloor (fun i => (l i : ℝ)) t B = gaps (wallIndex l) * floorScale n t B := by
  rw [gaps_wallIndex l hl]
  simp only [filter_below_eq_Iio]
  unfold gaussianFloor floorScale
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun j _ => ?_
  rw [← prod_mul_distrib]
  refine prod_congr rfl fun i hi => ?_
  have hij : i < j := mem_Iio.mp hi
  have hv : i.val ≤ j.val := hij.le
  rw [Nat.cast_add, Nat.cast_sub (hl hij.le), Nat.cast_sub hv]
  simp only [gaussianGap]
  ring

theorem floorScale_eq_pow (n : ℕ) (t B : ℝ) :
    floorScale n t B = (Real.exp (-B) / t) ^ (∑ j : Fin n, j.val) := by
  unfold floorScale
  simp only [prod_const, Fin.card_Iio]
  exact prod_pow_eq_pow_sum _ _ _

end FixedRank.Proxy

