import Errors.Repeated

/-! Erase a prescribed number of oversize occurrences. Repeated rows
remain available until all their occurrences have been erased. -/
namespace FixedRank.Placement
open Layers Errors

variable {d g m : ℕ} {s t u : Multiset (Shape d)}

/-- The surviving slots are `t` and the erased slots are `u`. -/
structure Erasure (g m : ℕ) (s t u : Multiset (Shape d)) : Prop where
  restore : t + u = s
  erased_card : u.card = m
  large : ∀ w ∈ u, g < mass w

theorem erase_occ (h : m ≤ occ g s) : ∃ t u, Erasure g m s t u := by
  induction m generalizing s with
  | zero => exact ⟨s,0,add_zero _,rfl,by simp⟩
  | succ m ih =>
    have hp : 0 < (s.filter fun w => g < mass w).card := Nat.lt_of_lt_of_le (Nat.succ_pos _) h
    obtain ⟨w,hw⟩ := Multiset.card_pos_iff_exists_mem.mp hp
    obtain ⟨hw,hg⟩ := Multiset.mem_filter.mp hw
    obtain ⟨r,rfl⟩ := Multiset.exists_cons_of_mem hw
    rw [occ_cons_of_lt r hg] at h
    obtain ⟨t,u,he⟩ := ih (s:=r) (by omega)
    refine ⟨t,w ::ₘ u,?_,?_,?_⟩
    · rw [Multiset.add_cons,he.restore]
    · rw [Multiset.card_cons,he.erased_card]
    · intro z hz
      rcases Multiset.mem_cons.mp hz with rfl | hz
      · exact hg
      · exact he.large z hz

namespace Erasure

theorem le (h : Erasure g m s t u) : t ≤ s :=
  (Multiset.le_add_right t u).trans_eq h.restore

theorem removed_le (h : Erasure g m s t u) : u ≤ s :=
  (Multiset.le_add_left u t).trans_eq h.restore

theorem card_add (h : Erasure g m s t u) : t.card + m = s.card := by
  rw [← h.restore,Multiset.card_add,h.erased_card]

theorem occ_add (h : Erasure g m s t u) : occ g t + m = occ g s := by
  have hf : (u.filter fun w => g < mass w) = u := Multiset.filter_eq_self.mpr h.large
  rw [← h.restore,occ,occ,Multiset.filter_add,hf,Multiset.card_add,h.erased_card]

theorem sum_add (h : Erasure g m s t u) : t.sum + u.sum = s.sum := by
  rw [← h.restore,Multiset.sum_add]

theorem head_add (h : Erasure g m s t u) : t.sum 0 + u.sum 0 = s.sum 0 :=
  congrFun h.sum_add 0

theorem mass_add (h : Erasure g m s t u) :
    mass t.sum + mass u.sum = mass s.sum := by
  rw [← h.sum_add]
  simp only [mass,Pi.add_apply,Finset.sum_add_distrib]

theorem tail_sum_add (h : Erasure g m s t u) :
    tail t.sum + tail u.sum = tail s.sum := by
  funext i
  exact congrFun h.sum_add i.succ

theorem tail_add (h : Erasure g m s t u) :
    mass (tail t.sum) + mass (tail u.sum) = mass (tail s.sum) := by
  rw [← h.tail_sum_add]
  simp only [mass,Pi.add_apply,Finset.sum_add_distrib]

theorem lower (h : Erasure g m s t u) (hs : ∀ w ∈ s, 2 ≤ mass w) :
    ∀ w ∈ t, 2 ≤ mass w := fun w hw => hs w (Multiset.mem_of_le h.le hw)

theorem large_mass_card (h : Erasure g m s t u) : u.card * (g+1) ≤ mass u.sum := by
  have hl := h.large
  clear h
  induction u using Multiset.induction_on with
  | empty => simp [mass]
  | @cons w u ih =>
    have hw := hl w (Multiset.mem_cons_self _ _)
    have hu := ih (fun z hz => hl z (Multiset.mem_cons_of_mem hz))
    rw [Multiset.card_cons,Nat.succ_mul,mass_cons]
    omega

theorem large_mass (h : Erasure g m s t u) : m * (g+1) ≤ mass u.sum := by
  rw [← h.erased_card]
  exact h.large_mass_card

theorem mass_bound (h : Erasure g m s t u) : mass t.sum + m * (g+1) ≤ mass s.sum :=
  (Nat.add_le_add_left h.large_mass _).trans_eq h.mass_add

theorem tail_bound (h : Erasure g m s t u) : mass (tail t.sum) ≤ mass (tail s.sum) :=
  (Nat.le_add_right _ _).trans_eq h.tail_add

theorem tail_budget {v : ℕ} (h : Erasure g m s t u) (hs : mass (tail s.sum) ≤ v) :
    mass (tail t.sum) ≤ v := h.tail_bound.trans hs

theorem head_tail_bound (h : Erasure g m s t u) :
    m * (g+1) ≤ u.sum 0 + mass (tail s.sum) := by
  have := h.large_mass
  have := h.tail_add
  have := mass_tail u.sum
  omega

theorem account (h : Erasure g m s t u) :
    mass s.sum = t.sum 0 + u.sum 0 + mass (tail s.sum) := by
  rw [h.head_add,mass_tail s.sum]

end Erasure
end FixedRank.Placement
