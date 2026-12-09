import Placement.Group
import Errors.Uniform

/-! Absolute bounds for the packet sums of `Placement.Group`.  Each packet
sum is a signed, filtered sum of evaluations, so it is bounded by the
number of terms times a uniform bound on the evaluations. -/
namespace FixedRank.Placement
open Layers Errors Finset
noncomputable section
variable {d T : ℕ}

/-- A signed sum is bounded by its number of terms times a uniform bound. -/
theorem abs_signed_sum_le {ι : Type*} (s : Finset ι) (k : ι → ℕ) (f : ι → ℤ) (U : ℤ)
    (hf : ∀ i, |f i| ≤ U) :
    |∑ i ∈ s, (-1 : ℤ)^(k i) * f i| ≤ (s.card : ℤ) * U := by
  calc _ ≤ ∑ i ∈ s, |(-1 : ℤ)^(k i) * f i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ s, U := sum_le_sum fun i _ => by
        rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
        exact hf i
    _ = (s.card : ℤ) * U := by rw [sum_const, nsmul_eq_mul]

/-- A filtered signed sum is bounded by its number of terms times a
nonnegative uniform bound. -/
theorem abs_signed_ite_le {ι : Type*} (s : Finset ι) (P : ι → Prop) [∀ i, Decidable (P i)]
    (k : ι → ℕ) (f : ι → ℤ) (U : ℤ) (hU : 0 ≤ U) (hf : ∀ i, |f i| ≤ U) :
    |∑ i ∈ s, if P i then (-1 : ℤ)^(k i) * f i else 0| ≤ (s.card : ℤ) * U := by
  calc _ ≤ ∑ i ∈ s, |if P i then (-1 : ℤ)^(k i) * f i else 0| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ s, U := sum_le_sum fun i _ => by
        split
        · rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
          exact hf i
        · rw [abs_zero]
          exact hU
    _ = (s.card : ℤ) * U := by rw [sum_const, nsmul_eq_mul]

/-- Double filtered signed sums. -/
theorem abs_double_signed_ite_le {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (P : ι → κ → Prop) [∀ i j, Decidable (P i j)] (k : ι → κ → ℕ) (f : ι → κ → ℤ)
    (U : ℤ) (hU : 0 ≤ U) (hf : ∀ i j, |f i j| ≤ U) :
    |∑ i ∈ s, ∑ j ∈ t, if P i j then (-1 : ℤ)^(k i j) * f i j else 0| ≤
      (s.card : ℤ) * (t.card : ℤ) * U := by
  calc _ ≤ ∑ i ∈ s, |∑ j ∈ t, if P i j then (-1 : ℤ)^(k i j) * f i j else 0| :=
        abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ s, (t.card : ℤ) * U :=
        sum_le_sum fun i _ => abs_signed_ite_le t (P i) (k i) (f i) U hU (hf i)
    _ = (s.card : ℤ) * (t.card : ℤ) * U := by rw [sum_const, nsmul_eq_mul, mul_assoc]

theorem packet_weight_bound (p : CoreSet T d) (l : Shape (d+2)) (U : ℤ) (hU : 0 ≤ U)
    (h : ∀ x : Fin (d+2), |evaluate p l (numerator (singleShape x))| ≤ U) :
    |∑ s ∈ packet p, weightTerm (tail l) s.val.sum| ≤ ((d+2:ℕ):ℤ) * U := by
  rw [packet_weight]
  have key := abs_signed_ite_le (univ : Finset (Fin (d+2)))
    (fun x => p.val.sum 0 = l 1 + x.val) (fun x => x.val)
    (fun x => evaluate p l (numerator (singleShape x))) U hU h
  rw [card_univ, Fintype.card_fin] at key
  exact key

theorem packet_charge_bound (p : CoreSet T d) (l : Shape (d+2)) (n : ℕ) (U : ℤ) (hU : 0 ≤ U)
    (h : ∀ x : Fin (d+2), |evaluate p l (numerator (singleShape x))| ≤ U) :
    |∑ s ∈ packet p, chargeSum n l s.val| ≤ ((d+2:ℕ):ℤ) * U := by
  rw [packet_charge]
  split
  · have key := abs_signed_sum_le (univ : Finset (Fin (d+2))) (fun x => x.val)
      (fun x => evaluate p l (numerator (singleShape x))) U h
    rw [card_univ, Fintype.card_fin] at key
    exact key
  · rw [abs_zero]
    exact mul_nonneg (Nat.cast_nonneg _) hU

theorem packet_contribution_bound (p : CoreSet T d) (l : Shape (d+2)) (n : ℕ) (U : ℤ)
    (hU : 0 ≤ U)
    (h : ∀ (x : Fin (d+3)) (y : Fin (d+2)),
      |evaluate p l
        (timesH (mass (tail (tail l)) - mass (minorShape x y) - mass (tail p.val.sum))
          (numerator (minorShape x y)))| ≤ U) :
    |∑ s ∈ packet p, contribution n l s.val| ≤ ((d+3:ℕ):ℤ) * ((d+2:ℕ):ℤ) * U := by
  rw [packet_contribution]
  have key := abs_double_signed_ite_le (univ : Finset (Fin (d+3))) (univ : Finset (Fin (d+2)))
    (fun x y => mass (tail l) + p.val.card ≤ n + mass p.val.sum + x.val ∧
      p.val.sum 0 + 1 ≤ l 1 + (x.succAbove y).val)
    (fun x y => x.val + y.val)
    (fun x y => evaluate p l
      (timesH (mass (tail (tail l)) - mass (minorShape x y) - mass (tail p.val.sum))
        (numerator (minorShape x y)))) U hU h
  simp only [card_univ, Fintype.card_fin] at key
  exact key

end
end FixedRank.Placement
