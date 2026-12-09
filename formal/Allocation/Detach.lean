import Allocation.Refinement
import Placement.Fiber

/-! Detaching one occurrence of a tag splits its rectangular factor.
Tags are kept separate until their multiplicities have been computed,
even if distinct tags yield identical rectangles. -/
namespace FixedRank.Allocation
open Placement Finset
noncomputable section
variable {d : ℕ} {u v : Multiset (ℕ × ℕ)} {e : ℕ × ℕ}

def tagRects (u : Multiset (ℕ × ℕ)) : Multiset (ℕ × ℕ) :=
  rectangles (tagMult u) (tagDegree u)

theorem tagRects_sum (u : Multiset (ℕ × ℕ)) :
    tagRects u = ∑ x ∈ u.toFinset, ({(u.count x, x.2)} : Multiset (ℕ × ℕ)) :=
  Finset.sum_coe_sort u.toFinset (fun x => ({(u.count x, x.2)} : Multiset (ℕ × ℕ)))

@[simp] theorem tagRects_zero : tagRects 0 = 0 := by
  rw [tagRects_sum]
  simp

/-- The rectangles belonging to all other tags. -/
def otherRects (e : ℕ × ℕ) (u : Multiset (ℕ × ℕ)) : Multiset (ℕ × ℕ) :=
  ∑ x ∈ u.toFinset.erase e, ({(u.count x, x.2)} : Multiset (ℕ × ℕ))

theorem tagRects_of_mem (he : e ∈ u) :
    tagRects u = (u.count e, e.2) ::ₘ otherRects e u := by
  rw [tagRects_sum, ← add_sum_erase _ _ (Multiset.mem_toFinset.mpr he),
    Multiset.singleton_add, otherRects]

theorem tagRects_cons (e : ℕ × ℕ) (u : Multiset (ℕ × ℕ)) :
    tagRects (e ::ₘ u) = (u.count e + 1, e.2) ::ₘ otherRects e u := by
  rw [tagRects_sum, Multiset.toFinset_cons,
    ← add_sum_erase _ _ (mem_insert_self e u.toFinset), erase_insert_eq_erase,
    Multiset.count_cons_self, Multiset.singleton_add]
  apply congrArg (fun z => (u.count e + 1, e.2) ::ₘ z)
  refine sum_congr rfl fun x hx => ?_
  rw [Multiset.count_cons_of_ne (mem_erase.mp hx).1]

theorem tagRects_cons_new (he : e ∉ u) :
    tagRects (e ::ₘ u) = (1, e.2) ::ₘ tagRects u := by
  have hn : e ∉ u.toFinset := fun h => he (Multiset.mem_toFinset.mp h)
  rw [tagRects_cons, Multiset.count_eq_zero_of_notMem he, otherRects,
    erase_eq_of_notMem hn, tagRects_sum]

theorem value_detach (B : Multiset (ℕ × ℕ)) (e : ℕ × ℕ) (u : Multiset (ℕ × ℕ))
    {t : Shape d} (ht : Antitone t) :
    value (B + tagRects (e ::ₘ u)) t ≤ value (B + ((1, e.2) ::ₘ tagRects u)) t := by
  by_cases he : e ∈ u
  · rw [tagRects_cons, tagRects_of_mem he]
    simp only [Multiset.add_cons]
    exact value_split (B + otherRects e u) (u.count e) e.2 ht
  · exact le_of_eq (by rw [tagRects_cons_new he])

theorem tagRects_add_disjoint (h : Disjoint u.toFinset v.toFinset) :
    tagRects (u + v) = tagRects u + tagRects v := by
  rw [tagRects_sum, Multiset.toFinset_add, sum_union h, tagRects_sum, tagRects_sum]
  apply congrArg₂ (· + ·)
  · refine sum_congr rfl fun x hx => ?_
    have hn : x ∉ v := fun hv => disjoint_left.mp h hx (Multiset.mem_toFinset.mpr hv)
    rw [Multiset.count_add, Multiset.count_eq_zero_of_notMem hn, add_zero]
  · refine sum_congr rfl fun x hx => ?_
    have hn : x ∉ u := fun hu => disjoint_right.mp h hx (Multiset.mem_toFinset.mpr hu)
    rw [Multiset.count_add, Multiset.count_eq_zero_of_notMem hn, zero_add]

end
end FixedRank.Allocation
