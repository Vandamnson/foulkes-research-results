import Layers.Formula

/-! A nonunit-letter pair is encoded by a disjoint union. On the left
its tag remembers scalar charge and tail degree. On the right it remembers
the degree. Replacing the weights at fixed tags preserves both core bounds
and the two quantities used in the layer constraint. -/
namespace FixedRank.Layers
open Multiset
variable {d T : ℕ}

abbrev PairLetter (d : ℕ) := Slot (d+2) ⊕ Slot (d+1)
abbrev PairTag := (ℕ × ℕ) ⊕ ℕ

def pairTag : PairLetter d → PairTag
  | .inl v => .inl (v 0, mass (tail v))
  | .inr v => .inr (mass v)

def pairWt : PairLetter d → Shape d
  | .inl v => tail v
  | .inr v => v

def pairDeg : PairTag → ℕ
  | .inl t => t.2
  | .inr n => n

theorem pairWt_mass (v : PairLetter d) : mass (pairWt v) = pairDeg (pairTag v) := by
  cases v <;> rfl

theorem pairTag_inj {v w : PairLetter d} (ht : pairTag v = pairTag w)
    (hw : pairWt v = pairWt w) : v = w := by
  cases v with
  | inl v =>
    cases w with
    | inl w =>
      have h0 : v 0 = w 0 := congrArg Prod.fst (Sum.inl.inj ht)
      apply congrArg Sum.inl
      funext i
      cases i using Fin.cases with
      | zero => exact h0
      | succ i => exact congrFun hw i
    | inr w => exact (Sum.inl_ne_inr ht).elim
  | inr v =>
    cases w with
    | inl w => exact (Sum.inr_ne_inl ht).elim
    | inr w => exact congrArg Sum.inr hw

theorem pairTag_surj (t : PairTag) (y : Shape d) (h : mass y = pairDeg t) :
    ∃ v : PairLetter d, pairTag v = t ∧ pairWt v = y := by
  cases t with
  | inl t =>
    let v : Slot (d+2) := Fin.cons t.1 y
    have h0 : v 0 = t.1 := by simp [v]
    have hy : tail v = y := by funext i; simp [tail,v]
    refine ⟨.inl v,?_,hy⟩
    change mass y = t.2 at h
    change Sum.inl (v 0, mass (tail v)) = (Sum.inl t : PairTag)
    rw [h0,hy,h]
  | inr n => exact ⟨.inr y,congrArg Sum.inr h,rfl⟩

private def mergePair {α β : Type} (s : Multiset α) (t : Multiset β) : Multiset (α ⊕ β) :=
  s.map Sum.inl + t.map Sum.inr

private theorem mergePair_inj {α β : Type} {s s' : Multiset α} {t t' : Multiset β}
    (h : mergePair s t = mergePair s' t') : s = s' ∧ t = t' := by
  let proj : α ⊕ β → Option α := Sum.elim some (fun _ => none)
  have hl (u : Multiset α) : (u.map Sum.inl).filterMap proj = u := by
    rw [filterMap_map]
    exact filterMap_some u
  have hr (u : Multiset β) : (u.map Sum.inr).filterMap proj = 0 := by
    induction u using Multiset.induction_on with
    | empty => rfl
    | cons v u ih =>
      rw [map_cons,filterMap_cons_none (f := proj) (Sum.inr v) (u.map Sum.inr) rfl,ih]
  have hs : s = s' := by
    have he := congrArg (Multiset.filterMap proj) h
    simpa only [mergePair,filterMap_add,hl,hr,add_zero] using he
  subst s'
  unfold mergePair at h
  exact ⟨rfl, Multiset.map_injective Sum.inr_injective (add_left_cancel h)⟩

private theorem mergePair_surj {α β : Type} (u : Multiset (α ⊕ β)) :
    ∃ s t, mergePair s t = u := by
  induction u using Multiset.induction_on with
  | empty => exact ⟨0,0,by simp [mergePair]⟩
  | cons v u ih =>
    obtain ⟨s,t,rfl⟩ := ih
    cases v with
    | inl x => exact ⟨x ::ₘ s,t,by rw [mergePair,map_cons,cons_add,mergePair]⟩
    | inr x => exact ⟨s,x ::ₘ t,by rw [mergePair,map_cons,add_cons,mergePair]⟩

def pairEncode (A : Core T T (d+2)) (B : Core T T (d+1)) : Multiset (PairLetter d) :=
  mergePair A.val B.val

theorem pairEncode_inj {A A' : Core T T (d+2)} {B B' : Core T T (d+1)}
    (h : pairEncode A B = pairEncode A' B') : A = A' ∧ B = B' := by
  obtain ⟨ha,hb⟩ := mergePair_inj h
  exact ⟨Subtype.ext ha,Subtype.ext hb⟩

private theorem sum_tail_map (s : Multiset (Slot (d+2))) :
    (s.map tail).sum = tail s.sum := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [map_cons,sum_cons,sum_cons]
    exact congrArg (fun t => tail v + t) ih

theorem pairEncode_sum (A : Core T T (d+2)) (B : Core T T (d+1)) :
    ((pairEncode A B).map pairWt).sum = tail A.val.sum + B.val.sum := by
  rw [pairEncode,mergePair,map_add,map_map,map_map,Multiset.sum_add]
  change (A.val.map tail).sum + (B.val.map (fun v => v)).sum = _
  rw [sum_tail_map, Multiset.map_id']

private theorem tagged_mass {α : Type} (tag : Slot d → α) (deg : α → ℕ)
    (hm : ∀ v, mass v = deg (tag v)) (s : Multiset (Slot d)) :
    ((s.map tag).map deg).sum = mass s.sum := by
  induction s using Multiset.induction_on with
  | empty => simp [mass]
  | cons v s ih => rw [map_cons,map_cons,sum_cons,ih,mass_cons,hm v]

private theorem core_of_tags {α : Type} (tag : Slot d → α) (deg : α → ℕ)
    (hm : ∀ v, mass v = deg (tag v)) (s : Multiset (Slot d)) (A : Core T T d)
    (hs : s.map tag = A.val.map tag) :
    mass s.sum ≤ T ∧ ∀ v ∈ s, 2 ≤ mass v ∧ mass v ≤ T := by
  constructor
  · rw [← tagged_mass tag deg hm s,hs,tagged_mass tag deg hm]
    exact A.property.1
  · intro v hv
    have hh : tag v ∈ A.val.map tag := hs ▸ Multiset.mem_map_of_mem tag hv
    obtain ⟨w,hw,he⟩ := mem_map.mp hh
    have heq : mass v = mass w := by rw [hm v,hm w,he]
    rw [heq]
    exact A.property.2 w hw

private def leftTag (v : Slot (d+2)) := (v 0,mass (tail v))

private theorem leftTag_sum (s : Multiset (Slot (d+2))) :
    ((s.map leftTag).map Prod.fst).sum = s.sum 0 := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [map_cons,map_cons,sum_cons,ih,sum_cons,Pi.add_apply,leftTag]

private theorem pair_tags (s : Multiset (Slot (d+2))) (t : Multiset (Slot (d+1))) :
    (mergePair s t).map pairTag = mergePair (s.map leftTag) (t.map mass) := by
  simp only [mergePair,map_add,map_map,Function.comp_def,pairTag,leftTag]

theorem pairEncode_closed (A : Core T T (d+2)) (B : Core T T (d+1))
    (s : Multiset (PairLetter d)) (hs : s.map pairTag = (pairEncode A B).map pairTag) :
    ∃ (A' : Core T T (d+2)) (B' : Core T T (d+1)),
      pairEncode A' B' = s ∧ A'.val.sum 0 = A.val.sum 0 ∧ B'.val.card = B.val.card := by
  obtain ⟨s₁,s₂,rfl⟩ := mergePair_surj s
  rw [pairEncode,pair_tags,pair_tags] at hs
  obtain ⟨h₁,h₂⟩ := mergePair_inj hs
  refine ⟨⟨s₁,core_of_tags leftTag (fun t => t.1+t.2) mass_tail s₁ A h₁⟩,
    ⟨s₂,core_of_tags mass id (fun _ => rfl) s₂ B h₂⟩,rfl,?_,?_⟩
  · change s₁.sum 0 = A.val.sum 0
    rw [← leftTag_sum s₁,h₁,leftTag_sum]
  · simpa only [card_map] using congrArg Multiset.card h₂

end FixedRank.Layers
