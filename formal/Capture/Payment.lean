import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Int

/-! Sum the inequalities for each target and auxiliary code. All weights
are integers, so the bounds need no division or positivity of the weights. -/
namespace FixedRank.Capture
open Finset
variable {α β γ : Type*}

/-- A cardinality bound converts the individual estimates into one bound
for the whole bucket, including when the bucket is empty. -/
theorem bucket_bound (q : Finset α) (weight : α → ℤ) (A B M V : ℤ)
    (hA : 0 ≤ A) (hB : 0 ≤ B) (hV : 0 ≤ V)
    (hw : ∀ x ∈ q, weight x ≤ B * V) (hcard : A * (q.card : ℤ) ≤ M) :
    A * (∑ x ∈ q, weight x) ≤ B * (M * V) := by
  calc
    _ ≤ A * (∑ _x ∈ q, B * V) := mul_le_mul_of_nonneg_left (sum_le_sum hw) hA
    _ = (A * (q.card : ℤ)) * (B * V) := by rw [sum_const, nsmul_eq_mul, mul_assoc]
    _ ≤ M * (B * V) := mul_le_mul_of_nonneg_right hcard (mul_nonneg hB hV)
    _ = _ := mul_left_comm _ _ _

/-- Each target can be charged once per code. No sign condition on A
or on the individual target payments is required here. -/
theorem payment [DecidableEq β] [Fintype γ] [DecidableEq γ]
    (S : Finset α) (f : α → β) (c : α → γ) (weight : α → ℤ) (pay : β → ℤ)
    (A B G : ℤ) (hB : 0 ≤ B) (hG : (∑ y ∈ S.image f, pay y) ≤ G)
    (hb : ∀ y ∈ S.image f, ∀ z : γ,
      A * (∑ x ∈ S with f x = y ∧ c x = z, weight x) ≤ B * pay y) :
    A * (∑ x ∈ S, weight x) ≤ (Fintype.card γ : ℤ) * B * G := by
  have hf : ∀ x ∈ S, f x ∈ S.image f := fun _ hx => mem_image_of_mem _ hx
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hG
    (mul_nonneg (Int.natCast_nonneg (Fintype.card γ)) hB))
  rw [← sum_fiberwise_of_maps_to hf weight, mul_sum, mul_sum]
  refine sum_le_sum fun y hy => ?_
  rw [← Finset.sum_fiberwise (S.filter fun x => f x = y) c weight, mul_sum]
  calc
    _ ≤ ∑ _z : γ, B * pay y := by
      refine sum_le_sum fun z _ => ?_
      rw [Finset.filter_filter]
      exact hb y hy z
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul, mul_assoc]

end FixedRank.Capture
