import Allocation.Detach

/-! A tag's first coordinate separates factors but does not affect
their character. Tags of degree zero contribute only scalar factors. -/
namespace FixedRank.Allocation
open Finset
variable {d : ℕ}

theorem tagRects_relabel (u : Multiset (ℕ × ℕ)) (f : ℕ × ℕ → ℕ × ℕ)
    (hi : Function.Injective f) (hd : ∀ e, (f e).2 = e.2) :
    tagRects (u.map f) = tagRects u := by
  rw [tagRects_sum, tagRects_sum, Multiset.toFinset_map, sum_image hi.injOn]
  refine sum_congr rfl fun x _ => ?_
  rw [Multiset.count_map_eq_count' f u hi, hd]

theorem tagRects_shift (u : Multiset (ℕ × ℕ)) (k : ℕ) :
    tagRects (u.map fun e => (e.1 + k, e.2)) = tagRects u := by
  refine tagRects_relabel u (fun e => (e.1 + k, e.2)) ?_ (fun _ => rfl)
  intro x y he
  have h : x.1 + k = y.1 + k := congrArg Prod.fst he
  have h₂ := congrArg Prod.snd he
  exact Prod.ext (Nat.add_right_cancel h) h₂

theorem value_scalar_tag (B u : Multiset (ℕ × ℕ)) (e : ℕ × ℕ) (he : e.2 = 0)
    (t : Shape d) : value (B + tagRects (e ::ₘ u)) t = value (B + tagRects u) t := by
  by_cases hm : e ∈ u
  · rw [tagRects_cons, tagRects_of_mem hm, he]
    simp only [Multiset.add_cons, value_discard]
  · rw [tagRects_cons_new hm, he, Multiset.add_cons, value_discard]

theorem value_scalar_tags (B u : Multiset (ℕ × ℕ)) (t : Shape d)
    (hu : ∀ e ∈ u, e.2 = 0) : value (B + tagRects u) t = value B t := by
  induction u using Multiset.induction_on with
  | empty => rw [tagRects_zero, add_zero]
  | cons e u ih =>
    rw [value_scalar_tag B u e (hu e (Multiset.mem_cons_self _ _)) t]
    exact ih fun x hx => hu x (Multiset.mem_cons_of_mem hx)

theorem tagRects_ignore_scalar (B u : Multiset (ℕ × ℕ)) (t : Shape d) :
    value (B + tagRects u) t = value (B + tagRects (u.filter fun e => e.2 ≠ 0)) t := by
  let P := u.filter fun e => e.2 ≠ 0
  let Z := u.filter fun e => ¬ e.2 ≠ 0
  have split : P + Z = u := Multiset.filter_add_not (fun e => e.2 ≠ 0) u
  have hd : Disjoint P.toFinset Z.toFinset := by
    refine disjoint_left.mpr fun _ hp hz => ?_
    exact (Multiset.mem_filter.mp (Multiset.mem_toFinset.mp hz)).2
      (Multiset.mem_filter.mp (Multiset.mem_toFinset.mp hp)).2
  have hz : ∀ e ∈ Z, e.2 = 0 := fun _ he => not_not.mp (Multiset.mem_filter.mp he).2
  calc
    value (B + tagRects u) t = value (B + tagRects (P + Z)) t := by rw [split]
    _ = value (B + tagRects P) t := by
      rw [tagRects_add_disjoint hd, ← add_assoc]
      exact value_scalar_tags _ _ _ hz

end FixedRank.Allocation
