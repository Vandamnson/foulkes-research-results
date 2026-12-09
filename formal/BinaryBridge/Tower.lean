import BinaryBridge.Interpolation
import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Finset.Max

namespace FixedRank.BinaryBridge
open Finset Equiv
noncomputable section
variable {n : ℕ} {K : Type*} [Field K]

def exclusions (g : Fin n → Fin n → K) (l : List (Fin n)) : List (Fin n × K) :=
  l.flatMap (fun i => (Ioi i).toList.map fun j => (i,g i j))

omit [Field K] in
theorem count_exclusions (g : Fin n → Fin n → K) (l : List (Fin n)) (hl : l.Nodup)
    (i : Fin n) : ((exclusions g l).map Prod.fst).count i =
      if i ∈ l then n-1-i.val else 0 := by
  induction l with
  | nil => simp [exclusions]
  | cons j l ih =>
    obtain ⟨hj,hl'⟩ := List.nodup_cons.mp hl
    have h : exclusions g (j::l) =
        ((Ioi j).toList.map fun k => (j,g j k)) ++ exclusions g l := rfl
    rw [h,List.map_append,List.count_append,ih hl',List.map_map]
    have he : (Prod.fst ∘ (fun k => (j,g j k))) = fun _ => j := rfl
    rw [he,List.map_const',List.count_replicate,Finset.length_toList,Fin.card_Ioi]
    by_cases hij : j=i
    · subst j; simp [hj]
    · simp [hij,Ne.symm hij]

theorem tower {x : Perm (Fin n) → Fin n → K} {f : Perm (Fin n) → K}
    (hx : ∀ (i : Fin n) (v w : Perm (Fin n)), (∀ j, j < i → v j = w j) →
      (x v i = x w i ↔ v i = w i))
    (h : ∀ e : Fin n → ℕ, (∀ i, e i ≤ n-1-i.val) →
      ∑ w, f w * test (x w) e = 0) : ∀ w, f w = 0 := by
  classical
  apply interpolate h
  intro w
  let g := fun i j => x (w * swap i j) i
  let l := (univ : Finset (Fin n)).toList
  have hg (i j : Fin n) (hij : i < j) : ∀ t, t < i → (w * swap i j) t = w t := by
    intro t ht
    rw [Perm.mul_apply,swap_apply_of_ne_of_ne ht.ne (ht.trans hij).ne]
  refine ⟨exclusions g l,?_,?_,?_⟩
  · intro i
    rw [count_exclusions _ _ (Finset.nodup_toList _)]
    split <;> omega
  · intro u hu
    obtain ⟨i,_,hi⟩ := List.mem_flatMap.mp hu
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
    have hij := mem_Ioi.mp (mem_toList.mp hj)
    change x w i ≠ x (w * swap i j) i
    intro he
    have he' := (hx i _ _ (hg i j hij)).mp he.symm
    rw [Perm.mul_apply,swap_apply_left] at he'
    exact hij.ne (w.injective he'.symm)
  · intro v hv
    let D := univ.filter (fun i => v i ≠ w i)
    have hd : D.Nonempty := by
      by_contra hn
      apply hv
      apply Equiv.ext
      intro t
      by_contra hh
      exact hn ⟨t,mem_filter.mpr ⟨mem_univ _,hh⟩⟩
    let i := D.min' hd
    have hd' := (mem_filter.mp (D.min'_mem hd)).2
    have hp (t : Fin n) (ht : t < i) : v t = w t := by
      by_contra hne
      exact (not_le.mpr ht) (D.min'_le _ (mem_filter.mpr ⟨mem_univ _,hne⟩))
    let j := w.symm (v i)
    have hw : w j = v i := w.apply_symm_apply _
    have hij : i < j := by
      by_contra! hle
      rcases hle.eq_or_lt with he|hlt
      · exact hd' (hw.symm.trans (congrArg w he))
      · exact hlt.ne (v.injective ((hp j hlt).trans hw))
    refine ⟨(i,g i j),List.mem_flatMap.mpr ⟨i,mem_toList.mpr (mem_univ _),
      List.mem_map.mpr ⟨j,mem_toList.mpr (mem_Ioi.mpr hij),rfl⟩⟩,?_⟩
    change x v i = x (w * swap i j) i
    apply (hx i _ _ (fun t ht => (hp t ht).trans (hg i j hij t ht).symm)).mpr
    rw [Perm.mul_apply,swap_apply_left,hw]

end
end FixedRank.BinaryBridge
