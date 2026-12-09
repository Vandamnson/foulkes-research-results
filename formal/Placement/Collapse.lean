import Placement.Functional
import Layers.Oversize

/-! Summing over the erased row restores one horizontal factor.
When that row is long enough the transverse coefficient remains. -/
namespace FixedRank.Placement
open Errors Layers Finset
noncomputable section
variable {d g : ℕ}

theorem sum_row (μ v : Shape d) :
    (∑ w ∈ monomials d (mass μ - mass v), weightTerm μ (w+v)) = belowTerm μ v := by
  have he := slack_eq μ (0 : Shape d) v
  have hz : mass (0 : Shape d) = 0 := by simp [mass]
  rw [hz,Nat.sub_zero] at he
  have hb : belowTerm μ v =
      timesH (mass μ - mass v) (numerator (0 : Shape d)) (unfilled μ v) := by
    rw [← he]
    unfold belowTerm
    refine sum_congr rfl fun σ _ => ?_
    simp only [shifted,Pi.zero_apply,Nat.cast_zero,zero_sub,sub_neg_eq_add]
    have same (P : Prop) (D E : Decidable P) (a : ℤ) : @ite ℤ P D a 0 = @ite ℤ P E a 0 := by
      rw [Subsingleton.elim D E]
    exact same _ _ _ _
  rw [hb,timesH]
  refine sum_congr rfl fun w _ => ?_
  rw [add_comm w v,← evalWeight_empty,evalWeight_apply,unfilled_add]

theorem collapse_row (μ v : Shape (d+1)) (hl : Antitone μ) (hu : tail μ 0 ≤ g) :
    (∑ w ∈ monomials (d+1) (mass μ - mass v) with g < mass w, weightTerm μ (w+v)) =
      if g + mass v < mass μ then weightTerm (tail μ) (tail v) else 0 := by
  by_cases h : g + mass v < mass μ
  · rw [ite_eq_left h,filter_true_of_mem]
    · exact (sum_row μ v).trans (belowTerm_long μ v hl (by omega))
    · intro w hw
      have := (mem_monomials w).mp hw
      omega
  · rw [ite_eq_right h]
    refine sum_eq_zero fun w hw => ?_
    obtain ⟨hw,hw'⟩ := mem_filter.mp hw
    have := (mem_monomials w).mp hw
    omega

end
end FixedRank.Placement
