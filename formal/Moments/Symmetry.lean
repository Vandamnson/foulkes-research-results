import Saddle.Alphabet

/-! Unnormalized first and second moments on the homogeneous monomial
alphabet. A coordinate swap preserves the alphabet. Summing a row of the
second-moment matrix uses the fixed total degree of every monomial. -/
namespace FixedRank.Moments
open Finset Saddle
noncomputable section
variable {n : ℕ}

def first (g : ℕ) (i : Fin n) : ℝ := ∑ v : Cell n g, (power v i : ℝ)

def second (g : ℕ) (i j : Fin n) : ℝ :=
  ∑ v : Cell n g, (power v i : ℝ) * (power v j : ℝ)

theorem first_eq (g : ℕ) (i j : Fin n) : first g i = first g j := by
  unfold first
  apply Fintype.sum_equiv (permCell (Equiv.swap i j))
  intro v
  rw [power_permCell, Equiv.swap_apply_right]

theorem first_total (g : ℕ) (i : Fin n) :
    (n : ℝ) * first g i = (Fintype.card (Cell n g) : ℝ) * (g : ℝ) := by
  calc
    _ = ∑ _j : Fin n, first g i := by rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul]
    _ = ∑ j : Fin n, first g j := sum_congr rfl fun j _ => first_eq g i j
    _ = ∑ _v : Cell n g, (g : ℝ) := by
      unfold first
      rw [sum_comm]
      refine sum_congr rfl fun v _ => ?_
      rw [← Nat.cast_sum, power_sum]
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]

theorem second_comm (g : ℕ) (i j : Fin n) : second g i j = second g j i := by
  unfold second
  exact sum_congr rfl fun _ _ => mul_comm _ _

theorem second_off (g : ℕ) {i j k : Fin n} (hij : i ≠ j) (hik : i ≠ k) :
    second g i j = second g i k := by
  unfold second
  apply Fintype.sum_equiv (permCell (Equiv.swap j k))
  intro v
  rw [power_permCell, power_permCell, Equiv.swap_apply_of_ne_of_ne hij hik, Equiv.swap_apply_right]

theorem second_total (g : ℕ) {i j : Fin n} (hij : i ≠ j) :
    second g i i + ((n : ℝ)-1) * second g i j = (g : ℝ) * first g i := by
  have hn : 1 ≤ n := Nat.succ_le_of_lt ((Nat.zero_le i.val).trans_lt i.isLt)
  calc
    _ = second g i i + ∑ _k ∈ univ.erase i, second g i j := by
      rw [sum_const, nsmul_eq_mul, card_erase_of_mem (mem_univ i), card_univ,
        Fintype.card_fin, Nat.cast_sub hn, Nat.cast_one]
    _ = second g i i + ∑ k ∈ univ.erase i, second g i k := by
      exact congrArg (second g i i + ·)
        (sum_congr rfl fun k hk => second_off g hij (mem_erase.mp hk).1.symm)
    _ = ∑ k, second g i k := add_sum_erase univ (second g i) (mem_univ i)
    _ = _ := by
      unfold second first
      rw [sum_comm, mul_sum]
      refine sum_congr rfl fun v _ => ?_
      rw [← mul_sum, ← Nat.cast_sum, power_sum, mul_comm]

end
end FixedRank.Moments
