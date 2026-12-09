import Concentration.Character
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Multiset

/-! The total weight of multisets that meet a marked set is bounded by
summing the exact contribution for each possible marked letter. -/
namespace FixedRank.Concentration
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem mass_containing (w : ι → ℝ) (m : ℕ) (i : ι) :
    (∑ s : Sym ι (m+1) with i ∈ s.val, mass w s.val) = w i * charSum w m := by
  classical
  have he : (univ.filter (fun s : Sym ι (m+1) => i ∈ s.val)) =
      (univ : Finset (Sym ι m)).image (Sym.cons i) := by
    ext s
    constructor
    · intro hs
      have hi := (mem_filter.mp hs).2
      exact mem_image.mpr ⟨s.erase i hi, mem_univ _, Sym.cons_erase hi⟩
    · intro hs
      obtain ⟨t, _, rfl⟩ := mem_image.mp hs
      exact mem_filter.mpr ⟨mem_univ _, Sym.mem_cons_self i t⟩
  rw [he, sum_image (fun x _ y _ h => (Sym.cons_inj_right i x y).mp h), charSum, mul_sum]
  refine sum_congr rfl fun s _ => ?_
  change ((i ::ₘ s.val).map w).prod = w i * (s.val.map w).prod
  rw [Multiset.map_cons, Multiset.prod_cons]

theorem marked_mass_le {a : ℕ} (ha : 0 < a) (w : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (T : Finset ι) :
    (∑ s : Sym ι a with ∃ i ∈ T, i ∈ s.val, mass w s.val) ≤
      (∑ i ∈ T, w i) * charSum w (a-1) := by
  classical
  cases a with
  | zero => omega
  | succ m =>
    have hnon (s : Sym ι (m+1)) : 0 ≤ mass w s.val :=
      Multiset.prod_map_nonneg (fun i _ => hw i)
    have hterm (s : Sym ι (m+1)) (i : ι) :
        0 ≤ (if i ∈ s.val then mass w s.val else 0) := by
      split <;> first | exact hnon s | exact le_rfl
    calc
      _ ≤ ∑ s : Sym ι (m+1), ∑ i ∈ T, if i ∈ s.val then mass w s.val else 0 := by
        rw [sum_filter]
        refine sum_le_sum fun s _ => ?_
        by_cases hs : ∃ i ∈ T, i ∈ s.val
        · rw [ite_eq_left hs]
          obtain ⟨i, hi, him⟩ := hs
          have h := single_le_sum (f := fun j => if j ∈ s.val then mass w s.val else 0)
            (fun j _ => hterm s j) hi
          simpa only [ite_eq_left him] using h
        · rw [ite_eq_right hs]
          exact sum_nonneg fun i _ => hterm s i
      _ = ∑ i ∈ T, w i * charSum w m := by
        rw [sum_comm]
        refine sum_congr rfl fun i _ => ?_
        rw [← sum_filter, mass_containing]
      _ = _ := by simp only [Nat.succ_sub_one, sum_mul]

end FixedRank.Concentration
