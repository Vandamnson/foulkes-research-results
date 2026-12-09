import Capture.Profile
import Allocation.Cost
import Layers.Positive

/-! Every target of the right size occurs in the active sum, with
one distinguished row and an arbitrary partition without ones. -/
namespace FixedRank.Capture
open Allocation Placement Layers Finset
noncomputable section
variable {d a b r j N T : ℕ} {v : Multiset (ℕ × ℕ)}

def makeRow (d : ℕ) (e : ℕ × ℕ) : Shape (d+1) := Fin.cons e.1 (scalarRow d e.2)

theorem tag_makeRow (d : ℕ) (e : ℕ × ℕ) : tag (makeRow d e) = e := by
  have ht : tail (makeRow d e) = scalarRow d e.2 := by
    funext i
    simp [tail,makeRow]
  rw [tag,ht,mass_scalarRow]
  simp [makeRow]

theorem row_tags (d : ℕ) (u : Multiset (ℕ × ℕ)) : tags (u.map (makeRow d)) = u := by
  rw [tags, Multiset.map_map]
  exact (Multiset.map_congr rfl (fun e _ => tag_makeRow d e)).trans (Multiset.map_id' _)

theorem left_core (d : ℕ) (u : Multiset (ℕ × ℕ)) (hT : charge u + degree u ≤ T)
    (h : ∀ e ∈ u, 2 ≤ e.1 + e.2) :
    ∃ A : Core T T (d+2), tags A.val = u ∧ A.val.sum 0 = charge u := by
  let s := u.map (makeRow d)
  have ht : tags s = u := row_tags d u
  have hh : s.sum 0 = charge u := by rw [← tags_head_sum s,ht]; rfl
  have hd : mass (tail s.sum) = degree u := by rw [← degree_tags s,ht]
  have hm : mass s.sum ≤ T := by rw [mass_tail,hh,hd]; exact hT
  refine ⟨⟨s,hm,?_⟩,ht,hh⟩
  intro w hw
  have hw' : tag w ∈ u := ht ▸ Multiset.mem_map_of_mem tag hw
  exact ⟨by rw [mass_tail]; exact h (tag w) hw', (member_mass_le hw).trans hm⟩

theorem realize_target (d : ℕ) (hv : ∀ e ∈ v, 1 ≤ e.1 ∧ 1 ≤ e.2)
    (hj : 2 ≤ j) (hT : r + (degree v + j) = T)
    (hn : N + charge v + a = r) (hab : a < b) (z : ↥(noOnes N)) :
    ∃ p : CorePair T d, profile p = targetTags v j z.val.parts ∧
      active a b r (p.1.val.sum 0) p.2.val.card := by
  let w := z.val.parts.map (fun i => (i,0))
  have hw : charge w = N := by
    unfold charge w
    rw [Multiset.map_map]
    exact (congrArg Multiset.sum (Multiset.map_id' z.val.parts)).trans z.val.parts_sum
  have hw' : degree w = 0 := by simp [degree,w,Multiset.map_map]
  have hvw : charge (v+w) + degree (v+w) ≤ T := by
    rw [charge_add,degree_add,hw,hw']
    omega
  have hlow : ∀ e ∈ v+w, 2 ≤ e.1 + e.2 := by
    intro e he
    rcases Multiset.mem_add.mp he with he|he
    · have := hv e he
      omega
    · obtain ⟨i,hi,rfl⟩ := Multiset.mem_map.mp he
      exact (mem_filter.mp z.property).2 i hi
  obtain ⟨A,hA,ha⟩ := left_core d (v+w) hvw hlow
  let B : Core T T (d+1) :=
    ⟨{scalarRow d j}, by simpa using (show j ≤ T by omega), by
      intro x hx
      rw [Multiset.mem_singleton.mp hx,mass_scalarRow]
      omega⟩
  refine ⟨(A,B),?_,?_⟩
  · change (A.val.map (Sum.inl : Slot (d+2) → PairLetter d) +
      B.val.map (Sum.inr : Slot (d+1) → PairLetter d)).map pairTag = _
    rw [Multiset.map_add,Multiset.map_map]
    have he : A.val.map (pairTag ∘ (Sum.inl : Slot (d+2) → PairLetter d)) =
        (tags A.val).map Sum.inl := by rw [tags,Multiset.map_map]; rfl
    rw [he,hA]
    simp [B,pairTag,targetTags,w,add_comm]
  · change active a b r (A.val.sum 0) B.val.card
    rw [ha,charge_add,hw]
    have hb : B.val.card = 1 := Multiset.card_singleton _
    rw [hb]
    unfold active inBand
    omega

end
end FixedRank.Capture
