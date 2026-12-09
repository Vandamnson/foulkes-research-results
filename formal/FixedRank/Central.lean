import FixedRank.MatrixUnits

/-! The quadratic Casimir commutes with all matrix units. -/
namespace FixedRank.Radial.Action
open Finset
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]

private theorem product_bracket (X Y Z : Module.End ℂ V) :
    X * Y * Z - Z * (X * Y) = X * (Y * Z - Z * Y) + (X * Z - Z * X) * Y := by
  simp only [mul_sub, sub_mul, mul_assoc, sub_add_sub_cancel]

/-- Group the four terms according to which index the Kronecker delta fixes. -/
private theorem pair_bracket (A : Action d V) (i j k l : Ix d) :
    A.E i j * A.E j i * A.E k l - A.E k l * (A.E i j * A.E j i) =
      ((if i = k then A.E i j * A.E j l else 0) -
       (if i = l then A.E k j * A.E j i else 0)) +
      ((if j = k then A.E i l * A.E j i else 0) -
       (if j = l then A.E i j * A.E k i else 0)) := by
  rw [product_bracket, A.bracket, A.bracket]
  simp only [mul_sub, sub_mul, mul_ite, ite_mul, mul_zero, zero_mul]
  rw [sub_add_sub_comm, sub_add_sub_comm,
    add_comm (if j = l then A.E i j * A.E k i else 0)]

theorem C_commute (A : Action d V) (k l : Ix d) : Commute A.C (A.E k l) := by
  change A.C * A.E k l = A.E k l * A.C
  apply sub_eq_zero.mp
  simp only [C, sum_mul, mul_sum, ← sum_sub_distrib, pair_bracket, sum_add_distrib]
  rw [sum_comm]
  simp [sum_sub_distrib]

end FixedRank.Radial.Action
