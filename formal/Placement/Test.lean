import Placement.Group
import Errors.Uniform

/-! One constant for all transverse tests at a fixed rank. In the
two-column case the slack is fixed before applying the additive
functional, since each strip list has the prescribed total degree. -/
namespace FixedRank.Placement
open Errors Finset

variable {d : ℕ}

theorem minor_mass_bound (x : Fin (d+3)) (y : Fin (d+2)) :
    mass (minorShape x y) ≤ 2*(d+1) := by
  calc
    mass (minorShape x y) ≤ ∑ _i : Fin (d+1), (2 : ℕ) :=
      sum_le_sum fun i _ => minorShape_le_two x y i
    _ = 2*(d+1) := by simp [Nat.mul_comm]

theorem uniform_test (d : ℕ) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ (T : ℕ) (p : CoreSet T d) (l : Shape (d+2)) (U : ℤ), 0 ≤ U →
      (∀ L : List ℕ, L.sum ≤ 2*(d+1) → |evaluate p l (strips d L)| ≤ U) →
      (∀ L : List ℕ, L.sum ≤ 2*(d+1) →
        |evaluate p l (timesH (mass (tail (tail l)) - L.sum - mass (tail p.val.sum))
          (strips d L))| ≤ U) →
      |evaluate p l (numerator (0 : Shape d))| ≤ (C : ℤ)*U ∧
      (∀ x : Fin (d+2), |evaluate p l (numerator (singleShape x))| ≤ (C : ℤ)*U) ∧
      ∀ (x : Fin (d+3)) (y : Fin (d+2)),
        |evaluate p l (timesH (mass (tail (tail l)) - mass (minorShape x y) -
          mass (tail p.val.sum)) (numerator (minorShape x y)))| ≤ (C : ℤ)*U := by
  obtain ⟨K,hK⟩ := uniform_minor d
  refine ⟨K+1,by omega,?_⟩
  intro T p l U hU hplain hslack
  have hle : (K : ℤ)*U ≤ ((K+1 : ℕ) : ℤ)*U :=
    mul_le_mul_of_nonneg_right (by omega) hU
  refine ⟨?_,?_,?_⟩
  · calc
      |evaluate p l (numerator (0 : Shape d))| ≤ U := hplain [] (Nat.zero_le _)
      _ = (1 : ℤ)*U := (one_mul _).symm
      _ ≤ ((K+1 : ℕ) : ℤ)*U := mul_le_mul_of_nonneg_right (by omega) hU
  · intro x
    rw [singleShape_eq]
    refine (hK 0 x (evaluate p l) U hU ?_).trans hle
    intro L hL
    exact hplain L (hL.le.trans (minor_mass_bound 0 x))
  · intro x y
    let j := mass (tail (tail l)) - mass (minorShape x y) - mass (tail p.val.sum)
    let A : (Exponent d → ℤ) →+ (Exponent d → ℤ) := {
      toFun := timesH j
      map_zero' := by funext q; simp [timesH]
      map_add' := by
        intro F G
        funext q
        simp [timesH,Finset.sum_add_distrib] }
    refine (hK x y ((evaluate p l).comp A) U hU ?_).trans hle
    intro L hL
    have hb := hslack L (hL.le.trans (minor_mass_bound x y))
    rw [hL] at hb
    exact hb

end FixedRank.Placement
