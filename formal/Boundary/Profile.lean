import Layers.Positive

/-! One fixed left letter and a prescribed number of quadratic right
letters form a union of whole profile fibers. -/
namespace FixedRank.Boundary
open Layers Multiset
variable {T d c j m : ℕ}

def Family (c j m : ℕ) (p : CorePair T d) : Prop :=
  p.1.val.card = 1 ∧ p.1.val.sum 0 = c ∧ mass (tail p.1.val.sum) = j ∧
    p.2.val.card = m ∧ ∀ v ∈ p.2.val, mass v = 2

instance familyDec (c j m : ℕ) (p : CorePair T d) : Decidable (Family c j m p) := by
  unfold Family
  infer_instance

private def aLabel (v : Slot (d+2)) := (v 0,mass (tail v))

private theorem profile_split (p : CorePair T d) :
    profile p = (p.1.val.map aLabel).map Sum.inl + (p.2.val.map mass).map Sum.inr := by
  change (p.1.val.map Sum.inl + p.2.val.map Sum.inr : Multiset (PairLetter d)).map pairTag = _
  simp only [map_add,map_map,Function.comp_def,pairTag,aLabel]

private theorem profile_parts {p q : CorePair T d} (he : profile q = profile p) :
    q.1.val.map aLabel = p.1.val.map aLabel ∧ q.2.val.map mass = p.2.val.map mass := by
  let proj : PairTag → Option (ℕ × ℕ) := Sum.elim some (fun _ => none)
  have hl (s : Multiset (ℕ × ℕ)) : (s.map Sum.inl).filterMap proj = s := by
    rw [filterMap_map]
    exact filterMap_some s
  have hr (s : Multiset ℕ) : (s.map Sum.inr).filterMap proj = 0 := by
    induction s using Multiset.induction_on with
    | empty => rfl
    | cons v s ih =>
      rw [map_cons,filterMap_cons_none (f := proj) (Sum.inr v) (s.map Sum.inr) rfl,ih]
  rw [profile_split,profile_split] at he
  have hA : q.1.val.map aLabel = p.1.val.map aLabel := by
    have hh := congrArg (Multiset.filterMap proj) he
    simpa only [filterMap_add,hl,hr,add_zero] using hh
  rw [hA] at he
  exact ⟨hA,Multiset.map_injective Sum.inr_injective (add_left_cancel he)⟩

theorem family_closed {p q : CorePair T d} (hp : Family c j m p)
    (he : profile q = profile p) : Family c j m q := by
  obtain ⟨hA,hB⟩ := profile_parts he
  obtain ⟨hc,h0,hj,hm,hv⟩ := hp
  obtain ⟨u,hu⟩ := Multiset.card_eq_one.mp hc
  rw [hu,sum_singleton] at h0 hj
  rw [hu,map_singleton] at hA
  obtain ⟨v,hq,hlabel⟩ := Multiset.map_eq_singleton.mp hA
  have hcard : q.2.val.card = p.2.val.card := by
    simpa only [card_map] using congrArg Multiset.card hB
  refine ⟨by rw [hq,card_singleton],?_,?_,hcard.trans hm,?_⟩
  · rw [hq,sum_singleton]
    exact (congrArg Prod.fst hlabel).trans h0
  · rw [hq,sum_singleton]
    exact (congrArg Prod.snd hlabel).trans hj
  · intro w hw
    have hh : mass w ∈ p.2.val.map mass := hB ▸ Multiset.mem_map_of_mem mass hw
    obtain ⟨z,hz,hzw⟩ := mem_map.mp hh
    exact hzw.symm.trans (hv z hz)

end FixedRank.Boundary
