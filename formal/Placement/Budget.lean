import Placement.Erase
import Placement.Decompose
import Errors.Support

/-! A single degree budget for all three sources of signed error. -/
namespace FixedRank.Placement
open Layers Errors
noncomputable section
variable {d a n g : ℕ} {l : Shape (d+2)} {s : Multiset (Shape (d+1))}

def cost (h : ℕ) (t : Multiset (Shape (d+1))) : ℕ :=
  (residual h (scalars t)).sum + singles h (scalars t) + (positives t).sum 0

def eligible (n g : ℕ) (l : Shape (d+2)) (s : Multiset (Shape (d+1))) : Prop :=
  (occ g s = 0 ∧ crowded n (l 2) (mass (tail l)) s.card (mass s.sum)) ∨
  (1 ≤ occ g s ∧ mass s.sum + n + 1 ≤ mass (tail l) + s.card) ∨
  (2 ≤ occ g s ∧ mass s.sum = mass (tail l))

theorem budget_of_eligible (ha : a ≤ n) (hg : a ≤ g)
    (hs : ∀ w ∈ s, 2 ≤ mass w) (hv : mass (tail s.sum) ≤ mass (tail (tail l)))
    (he : eligible n g l s) :
    ∃ (m : ℕ) (t u : Multiset (Shape (d+1))),
      m ≤ 2 ∧ Erasure g m s t u ∧
      cost (2-m) t + 2*a ≤ l 1 + 5*mass (tail (tail l)) := by
  have ht : mass (tail l) = l 1 + mass (tail (tail l)) := mass_tail _
  have hu : l 2 ≤ mass (tail (tail l)) := slot_le_mass (tail (tail l)) 0
  rcases he with ⟨_,_,hc⟩ | ⟨ho,hc⟩ | ⟨ho,hc⟩
  · refine ⟨0,s,0,by decide,⟨by simp,by simp,by simp⟩,?_⟩
    rw [ht] at hc
    have hk := decompose_card s
    have hp := positives_card_le s
    have hi := many_residual (scalars_lower hs) ha (by omega : s.card ≤
      (scalars s).card + mass (tail (tail l))) (decompose_mass s) hu hc
    change cost 2 s + 2*a ≤ _
    unfold cost
    omega
  · obtain ⟨t,u,h⟩ := erase_occ ho
    refine ⟨1,t,u,by decide,h,?_⟩
    rw [ht] at hc
    have ht' := h.tail_bound.trans hv
    have hk := decompose_card t
    have hp := positives_card_le t
    have hcard := h.card_add
    have hm : mass s.sum = (scalars t).sum + (positives t).sum 0 + u.sum 0 +
        mass (tail s.sum) := by
      have ha' := h.head_add
      have he' := decompose_mass t
      rw [mass_tail t.sum] at he'
      rw [mass_tail s.sum]
      omega
    have ho' : g+1 ≤ u.sum 0 + mass (tail s.sum) := by
      have h1 := h.large_mass
      rw [mass_tail u.sum,one_mul] at h1
      have := h.tail_add
      omega
    have hi := one_residual (fun i hi => (show 1 ≤ 2 by decide).trans
      (scalars_lower (h.lower hs) i hi)) ha hg
      (by omega : s.card ≤ (scalars t).card + 1 + mass (tail (tail l))) hm hc ho'
    change cost 1 t + 2*a ≤ _
    unfold cost
    omega
  · obtain ⟨t,u,h⟩ := erase_occ ho
    refine ⟨2,t,u,by decide,h,?_⟩
    have ho' : 2*(g+1) ≤ u.sum 0 + mass (tail s.sum) := by
      have h1 := h.large_mass
      rw [mass_tail u.sum] at h1
      have := h.tail_add
      omega
    have hm : (scalars t).sum + (positives t).sum 0 + u.sum 0 +
        mass (tail s.sum) = l 1 + mass (tail (tail l)) := by
      have ha' := h.head_add
      have he' := decompose_mass t
      rw [mass_tail t.sum] at he'
      rw [mass_tail s.sum] at hc
      omega
    have hi := two_residual hg hm ho'
    change cost 0 t + 2*a ≤ _
    unfold cost
    omega

theorem budget (ha : a ≤ n) (hg : a ≤ g) (hl : Antitone l)
    (hs : ∀ w ∈ s, 2 ≤ mass w) (hv : mass (tail s.sum) ≤ mass (tail (tail l)))
    (he : remainder n g l s ≠ 0) :
    ∃ (m : ℕ) (t u : Multiset (Shape (d+1))),
      m ≤ 2 ∧ Erasure g m s t u ∧
      cost (2-m) t + 2*a ≤ l 1 + 5*mass (tail (tail l)) := by
  exact budget_of_eligible ha hg hs hv (support hl he)

end
end FixedRank.Placement
