import Hooks.ColumnSum

/-! The coefficient of binomial(t,j) counts use of j specified colors.
The recursion only uses the total in the first occupied color. -/
namespace FixedRank.Hooks
open Finset
noncomputable section

def used (F : Family) (k : ℕ) : ℕ → ℤ
  | 0 => if k = 0 then F 0 (fun _ => 0) else 0
  | j+1 => ∑ i ∈ Icc 1 k, used (fix F i) (k-i) j

def transform (F : Family) (k t N : ℕ) : ℤ :=
  ∑ j ∈ range (N+1), (t.choose j : ℤ) * used F k j

theorem transform_zero (F : Family) (k N : ℕ) :
    transform F k 0 N = if k = 0 then F 0 (fun _ => 0) else 0 := by
  rw [transform,sum_range_succ']
  simp [used]

theorem transform_step (F : Family) (k t N : ℕ) :
    transform F k (t+1) (N+1) =
      transform F k t (N+1) + ∑ i ∈ Icc 1 k, transform (fix F i) (k-i) t N := by
  unfold transform
  conv_lhs => rw [sum_range_succ']
  conv_rhs => lhs; rw [sum_range_succ']
  simp only [Nat.choose_succ_succ, Nat.cast_add, add_mul, Nat.choose_zero_right,
    Nat.cast_one, one_mul, sum_add_distrib]
  rw [add_comm (∑ j ∈ range (N+1), (t.choose j : ℤ) * used F k (j+1)), add_assoc]
  conv_rhs => rhs; rw [sum_comm]
  have he : (∑ j ∈ range (N+1), (t.choose j : ℤ) * used F k (j+1)) =
      ∑ j ∈ range (N+1), ∑ i ∈ Icc 1 k, (t.choose j : ℤ) * used (fix F i) (k-i) j := by
    exact sum_congr rfl fun j _ => by rw [used,mul_sum]
  rw [he,add_comm _ (used F k 0),← add_assoc]

end
end FixedRank.Hooks
