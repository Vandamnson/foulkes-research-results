import Allocation.Relabel
import Layers.PairTags

/-! A target profile keeps the reserved right factor separate from
the charged left factors. The scalar partition is retained in the
profile even though it does not change the transverse character. -/
namespace FixedRank.Capture
open Allocation Layers Finset
noncomputable section
variable {d : ℕ} {v v' : Multiset (ℕ × ℕ)} {j j' : ℕ} {r r' : Multiset ℕ}

def targetTags (v : Multiset (ℕ × ℕ)) (j : ℕ) (r : Multiset ℕ) : Multiset PairTag :=
  Sum.inr j ::ₘ (v + r.map (fun i => (i, 0))).map Sum.inl

private theorem positive_part (r : Multiset ℕ) (hv : ∀ e ∈ v, 1 ≤ e.2) :
    (v + r.map (fun i => (i, 0))).filter (fun e => e.2 ≠ 0) = v := by
  have hp : v.filter (fun e => e.2 ≠ 0) = v :=
    Multiset.filter_eq_self.mpr fun e he => Nat.ne_of_gt (hv e he)
  have hz : (r.map (fun i => (i, 0))).filter (fun e => e.2 ≠ 0) = 0 := by
    apply Multiset.filter_eq_nil.mpr
    intro e he
    obtain ⟨i, _, rfl⟩ := Multiset.mem_map.mp he
    exact not_not.mpr rfl
  rw [Multiset.filter_add, hp, hz, add_zero]

private theorem no_right (u : Multiset (ℕ × ℕ)) (j : ℕ) :
    (Sum.inr j : PairTag) ∉ u.map Sum.inl := by
  intro h
  obtain ⟨e, _, he⟩ := Multiset.mem_map.mp h
  exact Sum.inl_ne_inr he

theorem targetTags_inj (hv : ∀ e ∈ v, 1 ≤ e.2) (hv' : ∀ e ∈ v', 1 ≤ e.2)
    (he : targetTags v j r = targetTags v' j' r') : v = v' ∧ j = j' ∧ r = r' := by
  unfold targetTags at he
  have hj : j = j' := by
    have hm := Multiset.mem_cons_self (Sum.inr j : PairTag)
      ((v + r.map (fun i => (i, 0))).map Sum.inl)
    rw [he] at hm
    exact Sum.inr.inj ((Multiset.mem_cons.mp hm).resolve_right (no_right _ _))
  subst j'
  rw [Multiset.cons_inj_right] at he
  have hl := Multiset.map_injective Sum.inl_injective he
  have hp := congrArg (Multiset.filter (fun e : ℕ × ℕ => e.2 ≠ 0)) hl
  rw [positive_part r hv, positive_part r' hv'] at hp
  rw [hp] at hl
  have hi : Function.Injective (fun i : ℕ => (i, (0 : ℕ))) := fun _ _ h =>
    congrArg Prod.fst h
  exact ⟨hp, rfl, Multiset.map_injective hi (add_left_cancel hl)⟩

private def pairRects (u : Multiset PairTag) : Multiset (ℕ × ℕ) :=
  rectangles (fun x : ↥u.toFinset => u.count x.val) (fun x => pairDeg x.val)

private theorem pairRects_sum (u : Multiset PairTag) :
    pairRects u = ∑ x ∈ u.toFinset, ({(u.count x, pairDeg x)} : Multiset (ℕ × ℕ)) :=
  Finset.sum_coe_sort u.toFinset (fun x => ({(u.count x, pairDeg x)} : Multiset (ℕ × ℕ)))

private theorem pairRects_right (u : Multiset (ℕ × ℕ)) (j : ℕ) :
    pairRects (Sum.inr j ::ₘ u.map Sum.inl) = (1, j) ::ₘ tagRects u := by
  let f : ℕ × ℕ → PairTag := Sum.inl
  have hi : Function.Injective f := Sum.inl_injective
  have hn : Sum.inr j ∉ (u.map f).toFinset := fun h =>
    no_right u j (Multiset.mem_toFinset.mp h)
  have hc (e : ℕ × ℕ) : (Sum.inr j ::ₘ u.map f).count (f e) = u.count e := by
    have hne : f e ≠ Sum.inr j := Sum.inl_ne_inr
    rw [Multiset.count_cons_of_ne hne, Multiset.count_map_eq_count' f u hi]
  change pairRects (Sum.inr j ::ₘ u.map f) = _
  rw [pairRects_sum, Multiset.toFinset_cons, sum_insert hn,
    Multiset.count_cons_self, Multiset.count_eq_zero_of_notMem (no_right u j),
    Multiset.singleton_add]
  change (1, j) ::ₘ _ = _
  apply congrArg (fun z => (1, j) ::ₘ z)
  rw [Multiset.toFinset_map, sum_image hi.injOn, tagRects_sum]
  refine sum_congr rfl fun e _ => ?_
  rw [hc, show pairDeg (f e) = e.2 from rfl]

theorem value_targetTags (v : Multiset (ℕ × ℕ)) (j : ℕ) (r : Multiset ℕ)
    (t : Shape d) (hv : ∀ e ∈ v, 1 ≤ e.2) :
    value (rectangles (fun x : ↥(targetTags v j r).toFinset =>
      (targetTags v j r).count x.val) (fun x => pairDeg x.val)) t =
      value ((1, j) ::ₘ tagRects v) t := by
  change value (pairRects (targetTags v j r)) t = _
  rw [targetTags, pairRects_right]
  have h := tagRects_ignore_scalar {(1, j)} (v + r.map (fun i => (i, 0))) t
  rw [positive_part r hv, Multiset.singleton_add, Multiset.singleton_add] at h
  exact h

end
end FixedRank.Capture
