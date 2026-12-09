import BinarySource.Source
import BinarySource.Compositions
import Mathlib.Data.Nat.Choose.Bounds

/-! Fold the last coordinate into the first. Choose a listing of each
folded multiset and lift that listing to the original letters. The last
coordinates in the lifted order form a weak composition and recover
all the original letters, even if the folded multiset has repetitions. -/
namespace FixedRank.LowerCost
open BinaryBridge
variable {d a b : ℕ}

def foldLast (v : Shape (d+1)) : Shape d :=
  fun i => v i.castSucc + if i = 0 then v (Fin.last (d+1)) else 0

theorem mass_foldLast (v : Shape (d+1)) : mass (foldLast v) = mass v := by
  unfold mass foldLast
  rw [Finset.sum_add_distrib,Fin.sum_univ_castSucc v]
  simp

private theorem fold_sum (s : Multiset (Shape (d+1))) :
    (s.map foldLast).sum = foldLast s.sum := by
  induction s using Multiset.induction_on with
  | empty => funext i; simp [foldLast]
  | cons v s ih =>
    rw [Multiset.map_cons,Multiset.sum_cons,Multiset.sum_cons,ih]
    funext i
    simp only [foldLast,Pi.add_apply]
    split <;> omega

private theorem align {α β : Type*} (f : α → β) (s : Multiset α) (l : List β)
    (h : (l : Multiset β) = s.map f) :
    ∃ w : List α, (w : Multiset α) = s ∧ w.map f = l := by
  induction l generalizing s with
  | nil => exact ⟨[],(Multiset.map_eq_zero.mp h.symm).symm,rfl⟩
  | cons x l ih =>
    have hx : x ∈ s.map f := by rw [← h]; simp
    obtain ⟨v,hv,rfl⟩ := Multiset.mem_map.mp hx
    obtain ⟨t,rfl⟩ := Multiset.exists_cons_of_mem hv
    rw [← Multiset.cons_coe,Multiset.map_cons] at h
    obtain ⟨w,hw,hf⟩ := ih t ((Multiset.cons_inj_right _).mp h)
    refine ⟨v :: w,?_,?_⟩
    · rw [← Multiset.cons_coe,hw]
    · rw [List.map_cons,hf]

private abbrev Config (a b : ℕ) (l : Shape d) := {s : Multiset (Shape d) //
  s.card = a ∧ (∀ v ∈ s, mass v = b) ∧ ∀ i, (s.sum i : ℤ) = l i}

private def folded {l : Shape (d+1)} (s : Config a b l) : Config a b (foldLast l) := by
  refine ⟨s.val.map foldLast,(Multiset.card_map _ _).trans s.property.1,?_,?_⟩
  · intro v hv
    obtain ⟨w,hw,rfl⟩ := Multiset.mem_map.mp hv
    exact (mass_foldLast w).trans (s.property.2.1 w hw)
  · intro i
    have h : s.val.sum = l := funext fun j => Nat.cast_injective (s.property.2.2 j)
    rw [fold_sum,h]

private theorem component_sum (s : Multiset (Shape d)) (i : Fin (d+1)) :
    (s.map (fun v => v i)).sum = s.sum i := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons x xs ih => simp [ih]

private theorem record {l : Shape d} (s : Config a b l) (w : List (Shape d))
    (hw : (w : Multiset (Shape d)) = s.val) (i : Fin (d+1)) :
    ∃ y : Word (l i) a (l i), y.val = w.map (fun v => v i) := by
  have hs : (w.map (fun v => v i)).sum = l i := by
    have he : s.val.sum i = l i := Nat.cast_injective (s.property.2.2 i)
    rw [← component_sum,← hw,Multiset.map_coe] at he
    exact he
  refine ⟨⟨_,?_,?_,hs⟩,rfl⟩
  · rw [List.length_map,← Multiset.coe_card,hw,s.property.1]
  · intro x hx
    exact (List.le_sum_of_mem hx).trans_eq hs

private theorem recover_row {v w : Shape (d+1)} (h : foldLast v = foldLast w)
    (hl : v (Fin.last (d+1)) = w (Fin.last (d+1))) : v = w := by
  funext i
  refine Fin.lastCases hl (fun j => ?_) i
  have he := congrFun h j
  simp only [foldLast,hl] at he
  exact Nat.add_right_cancel he

private theorem recover_list {w z : List (Shape (d+1))}
    (h : w.map foldLast = z.map foldLast)
    (hl : w.map (fun v => v (Fin.last (d+1))) = z.map (fun v => v (Fin.last (d+1)))) :
    w = z := by
  induction w generalizing z with
  | nil => simpa using h.symm
  | cons v w ih =>
    cases z with
    | nil => simp at h
    | cons u z =>
      obtain ⟨hv,h⟩ := List.cons.inj h
      obtain ⟨hv',hl⟩ := List.cons.inj hl
      exact congrArg₂ List.cons (recover_row hv hv') (ih h hl)

theorem collapse_word (a b : ℕ) (l : Shape (d+1)) :
    weightCount a b (d:=d+1) (fun i => l i) ≤
      weightCount a b (d:=d) (fun i => (foldLast l) i) *
        Nat.card (Word (l (Fin.last (d+1))) a (l (Fin.last (d+1)))) := by
  choose w hw hmap using fun s : Config a b l =>
    align foldLast s.val (s.val.map foldLast).toList (Multiset.coe_toList _)
  choose y hy using fun s : Config a b l => record s (w s) (hw s) (Fin.last (d+1))
  let f := fun s : Config a b l => (folded s,y s)
  have hinj : Function.Injective f := by
    intro s t he
    have h₁ : folded s = folded t := congrArg Prod.fst he
    have h₂ : y s = y t := congrArg Prod.snd he
    have hm : s.val.map foldLast = t.val.map foldLast := congrArg Subtype.val h₁
    have hp : (w s).map foldLast = (w t).map foldLast := by rw [hmap,hmap,hm]
    have ht : (w s).map (fun v => v (Fin.last (d+1))) =
        (w t).map (fun v => v (Fin.last (d+1))) := by rw [← hy,← hy,h₂]
    exact Subtype.ext (by rw [← hw s,← hw t,recover_list hp ht])
  let : Finite (Config a b (foldLast l)) :=
    weight_finite a b (d:=d) (fun i => (foldLast l) i)
  have h := Nat.card_le_card_of_injective f hinj
  rw [Nat.card_prod] at h
  exact h

theorem collapse (a b : ℕ) (l : Shape (d+1)) :
    weightCount a b (d:=d+1) (fun i => l i) ≤
      weightCount a b (d:=d) (fun i => (foldLast l) i) *
        (a+l (Fin.last (d+1)))^(l (Fin.last (d+1))) := by
  refine (collapse_word a b l).trans (Nat.mul_le_mul_left _ ?_)
  rw [BinarySource.word_card_choose_sum]
  exact (Nat.choose_le_pow _ _).trans (Nat.pow_le_pow_left (by omega) _)

end FixedRank.LowerCost
