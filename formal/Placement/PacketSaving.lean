import Placement.Regroup
import Placement.Group
import Placement.Saving

/-! The cost saving applies to every representative of any nonzero group. -/
namespace FixedRank.Placement
open Finset Errors Layers
noncomputable section
variable {d a b n g T C H : ℕ} {l : Shape (d+2)}

theorem packet_support (p : CoreSet T d) (ha : a ≤ n) (hg : a ≤ g)
    (hl : Antitone l) (hne : (∑ s ∈ packet p, grouped n g l s.val) ≠ 0) :
    mass (tail p.val.sum) ≤ mass (tail (tail l)) ∧ eligible a g l p.val := by
  obtain ⟨s,hs,he⟩ := exists_ne_zero_of_sum_ne_zero hne
  have h : tags s.val = tags p.val := (mem_filter.mp hs).2
  have ht := grouped_tail he
  have hb := grouped_eligible ha hg hl he
  rw [tags_tail_mass h] at ht
  unfold eligible at hb
  rw [tags_occ h,tags_card h,tags_mass h] at hb
  exact ⟨ht,hb⟩

theorem packet_saving (p : CoreSet T d) (ha : a ≤ n) (hg : a ≤ g) (hab : a < b)
    (hl : Antitone l) (hne : (∑ s ∈ packet p, grouped n g l s.val) ≠ 0)
    (hsep : 5*mass (tail (tail l)) + H + buffer a (l 1) C ≤ a) :
    ∃ (m : ℕ) (t u : Multiset (Shape (d+1))),
      m ≤ 2 ∧ Erasure g m p.val t u ∧
      ∀ z : ℕ, z ≤ (positives t).sum 0 + H →
        ∃ N : ℕ, N + z + a = l 1 ∧ active a b (l 1) (N+z) 1 ∧
          (a+2)^C * Nat.card (ScalarFiber (2-m) (scalars t).card
            (scalars t).sum (singles (2-m) (scalars t))) ≤ noOnesCount N := by
  obtain ⟨hv,he⟩ := packet_support p ha hg hl hne
  exact saving_of_eligible le_rfl hg hab (fun w hw => (p.property.2 w hw).1) hv he hsep

end
end FixedRank.Placement
