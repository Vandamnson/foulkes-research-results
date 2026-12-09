import Placement.Functional
import Placement.Tags
import Errors.OneMinor
import Errors.TwoMinor

/-! Sum first within a fixed multiset of tags. The remaining functional
sees whole products and the target shape is unchanged. -/
namespace FixedRank.Placement
open Finset Layers Errors
noncomputable section
variable {d T : ℕ}

abbrev CoreSet (T d : ℕ) := Core T T (d+2)

def packet (p : CoreSet T d) :=
  univ.filter (fun s : CoreSet T d => tags s.val = tags p.val)

def evaluate (p : CoreSet T d) (l : Shape (d+2)) : (Exponent d → ℤ) →+ ℤ :=
  evalFamily (tail (tail l)) (packet p) (fun s => tail s.val.sum)

theorem evaluate_eq (p : CoreSet T d) (l : Shape (d+2)) (F : Exponent d → ℤ) :
    evaluate p l F = ∑ s ∈ packet p, F (unfilled (tail (tail l)) (tail s.val.sum)) :=
  evalFamily_apply _ _ _ _

theorem packet_weight (p : CoreSet T d) (l : Shape (d+2)) :
    (∑ s ∈ packet p, weightTerm (tail l) s.val.sum) =
      ∑ x : Fin (d+2), if p.val.sum 0 = l 1 + x.val then
        (-1 : ℤ)^x.val * evaluate p l (numerator (singleShape x)) else 0 := by
  simp_rw [weightTerm_single]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [evaluate_eq,mul_sum,ite_sum_zero]
  refine sum_congr rfl fun s hs => ?_
  have ht : tags s.val = tags p.val := (mem_filter.mp hs).2
  rw [tags_heads ht]
  rfl

theorem packet_charge (p : CoreSet T d) (l : Shape (d+2)) (n : ℕ) :
    (∑ s ∈ packet p, chargeSum n l s.val) =
      if p.val.sum 0 + n + 1 = l 1 + p.val.card then
        ∑ x : Fin (d+2), (-1 : ℤ)^x.val * evaluate p l (numerator (singleShape x))
      else 0 := by
  simp_rw [evaluate_eq,mul_sum]
  conv_rhs => enter [2]; rw [sum_comm]
  rw [ite_sum_zero]
  refine sum_congr rfl fun s hs => ?_
  have ht : tags s.val = tags p.val := (mem_filter.mp hs).2
  rw [chargeSum_single,tags_heads ht,tags_card ht]
  rfl

theorem packet_contribution (p : CoreSet T d) (l : Shape (d+2)) (n : ℕ) :
    (∑ s ∈ packet p, contribution n l s.val) =
      ∑ x : Fin (d+3), ∑ y : Fin (d+2),
        if mass (tail l) + p.val.card ≤ n + mass p.val.sum + x.val ∧
            p.val.sum 0 + 1 ≤ l 1 + (x.succAbove y).val then
          (-1 : ℤ)^(x.val+y.val) * evaluate p l
            (timesH (mass (tail (tail l)) - mass (minorShape x y) - mass (tail p.val.sum))
              (numerator (minorShape x y)))
        else 0 := by
  simp_rw [contribution_minor]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun y _ => ?_
  rw [evaluate_eq,mul_sum,ite_sum_zero]
  refine sum_congr rfl fun s hs => ?_
  have ht : tags s.val = tags p.val := (mem_filter.mp hs).2
  rw [tags_heads ht,tags_card ht,tags_mass ht,tags_tail_mass ht]

end
end FixedRank.Placement
