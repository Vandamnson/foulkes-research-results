import Allocation.Refinement
import Series.PairCoefficient
import Mathlib.Algebra.Order.Group.Multiset

/-! A product of linear factors is the word character. The symmetric
pair estimate therefore applies directly to rectangle multisets. -/
namespace FixedRank.Allocation
open Series Radial Radial.Words Finset
noncomputable section

variable {d : ℕ}

private def linearLabel (i : Ix d) : Block d 1 1 :=
  ⟨{unitVec i},Multiset.card_singleton _,by
    intro v hv
    rw [Multiset.mem_singleton.mp hv,mass_unitVec]⟩

private theorem linearLabel_bijective (d : ℕ) : Function.Bijective (linearLabel (d:=d)) := by
  constructor
  · intro i j h
    have he : ({unitVec i} : Multiset (Shape d)) = {unitVec j} := congrArg Subtype.val h
    have hi := congrFun (Multiset.singleton_inj.mp he) i
    by_contra hne
    unfold unitVec at hi
    rw [Pi.single_eq_same,Pi.single_eq_of_ne hne] at hi
    exact Nat.one_ne_zero hi
  · intro y
    obtain ⟨v,hv⟩ := Multiset.card_eq_one.mp y.property.1
    have hm : mass v = 1 := y.property.2 v (by rw [hv]; exact Multiset.mem_singleton_self _)
    obtain ⟨i,rfl⟩ := eq_single_of_mass_eq_one hm
    exact ⟨i,Subtype.ext hv.symm⟩

theorem character_linear (d : ℕ) (α : Type) [Fintype α] :
    character d (Multiset.replicate (Fintype.card α) (1,1)) =
      counts (wordWt (α:=α) (d:=d)) := by
  let a : α → ℕ := fun _ => 1
  have hr : rectangles a a = Multiset.replicate (Fintype.card α) (1,1) := by
    unfold rectangles a
    rw [sum_const,card_univ,Multiset.nsmul_singleton]
  let e : Word α d ≃ ProdLabel a a d :=
    Equiv.piCongrRight (fun _ : α => Equiv.ofBijective _ (linearLabel_bijective d))
  have hw (w : Word α d) : prodWt a a (e w) = wordWt w := by
    funext i
    rw [prodWt,Finset.sum_apply,wordWt]
    refine sum_congr rfl fun s _ => ?_
    change ({unitVec (w s)} : Multiset (Shape d)).sum i = if w s = i then 1 else 0
    rw [Multiset.sum_singleton,unitVec]
    by_cases hs : w s = i
    · rw [ite_eq_left hs,hs,Pi.single_eq_same]
    · rw [ite_eq_right hs,Pi.single_eq_of_ne (Ne.symm hs)]
  rw [← hr,← counts_character]
  symm
  funext p
  unfold counts
  apply congrArg (Nat.cast : ℕ → ℤ)
  apply Nat.card_congr
  refine Equiv.subtypeEquiv e fun w => ?_
  rw [hw]

theorem value_linear_pair (k : ℕ) {t : Shape d} (ht : Antitone t) (h : 2 ≤ t 0) :
    value (Multiset.replicate (k+2) (1,1)) t ≤
      ((k+2 : ℕ) : ℤ)^2 * value ((1,2) ::ₘ Multiset.replicate k (1,1)) t := by
  have hA := character_linear d (Fin 2 ⊕ Fin k)
  rw [Fintype.card_sum,Fintype.card_fin,Fintype.card_fin,Nat.add_comm 2] at hA
  have hB := character_linear d (Fin k)
  rw [Fintype.card_fin] at hB
  have hc (u : Multiset (ℕ × ℕ)) :
      character d ((1,2) ::ₘ u) = timesH 2 (character d u) := by
    unfold character
    rw [blocks_cons]
    exact block_one_left _ _
  unfold value
  rw [hA,hc,hB,clear_timesH]
  have hp := pair_coefficient (Fin k) t ht h
  rw [Fintype.card_fin] at hp
  exact hp

end
end FixedRank.Allocation
