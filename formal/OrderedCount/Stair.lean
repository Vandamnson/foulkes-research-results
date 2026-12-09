import BinaryBridge.Path
import FixedRank.Binary
import Mathlib.Data.Multiset.Sort
import Mathlib.Data.List.OfFn
import Mathlib.Data.Fintype.Perm
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! An increasing staircase makes equal row lengths distinguishable.
The positions in the original sorted list are recovered by ranking
the permuted outputs. -/
namespace FixedRank.OrderedCount
open Finset Equiv BinaryBridge
variable {a b r : ℕ}

theorem sorted_rows (s : Sym (Fin (b+1)) a) :
    ∃ f : Fin a → Fin (b+1), Monotone f ∧
      (List.ofFn f : Multiset (Fin (b+1))) = s.val := by
  have aux (l : List (Fin (b+1))) (hl : l.length = a) (hs : l.Pairwise (· ≤ ·)) :
      ∃ f : Fin a → Fin (b+1), Monotone f ∧ List.ofFn f = l := by
    subst a
    refine ⟨l.get, ?_, List.ofFn_get l⟩
    intro i j hij
    rcases hij.eq_or_lt with he|he
    · exact le_of_eq (congrArg l.get he)
    · exact List.pairwise_iff_getElem.mp hs i.val j.val i.isLt j.isLt he
  obtain ⟨f,hf,he⟩ := aux (s.val.sort (· ≤ ·))
    ((Multiset.length_sort _).trans s.property) (Multiset.pairwise_sort _ _)
  exact ⟨f,hf,by rw [he,Multiset.sort_eq]⟩

theorem order_rank (f : Fin a → ℕ) (hf : StrictMono f) (σ : Perm (Fin a)) (i : Fin a) :
    (∑ j, if f (σ j) < f (σ i) then (1:ℕ) else 0) = (σ i).val := by
  rw [Equiv.sum_comp σ (fun j => if f j < f (σ i) then (1:ℕ) else 0)]
  simp only [hf.lt_iff_lt,sum_boole,Nat.cast_id,filter_gt_eq_Iio,Fin.card_Iio]

theorem rank_unique (f g : Fin a → ℕ) (hf : StrictMono f) (hg : StrictMono g)
    (σ τ : Perm (Fin a)) (he : (fun i => f (σ i)) = (fun i => g (τ i))) :
    σ = τ ∧ f = g := by
  have h (i : Fin a) : f (σ i) = g (τ i) := congrFun he i
  have hp : σ = τ := by
    ext i
    rw [← order_rank f hf σ i,← order_rank g hg τ i]
    simp only [h]
  subst τ
  refine ⟨rfl,?_⟩
  funext i
  obtain ⟨j,rfl⟩ := σ.surjective i
  exact h j

def stairs (f : Fin a → Fin (b+1)) (i : Fin a) : ℕ := (f i).val + i.val

theorem stairs_strict {f : Fin a → Fin (b+1)} (hf : Monotone f) :
    StrictMono (stairs f) := by
  intro i j hij
  exact Nat.add_lt_add_of_le_of_lt (hf hij.le) hij

theorem stairs_weight {s : Sym (Fin (b+1)) a} {f : Fin a → Fin (b+1)}
    (he : (List.ofFn f : Multiset (Fin (b+1))) = s.val) (σ : Perm (Fin a)) :
    (List.ofFn (fun i => stairs f (σ i))).sum = binaryWeight s + a*(a-1)/2 := by
  rw [Fin.sum_ofFn,Equiv.sum_comp σ (stairs f)]
  have h : binaryWeight s = ∑ i, (f i).val := by
    change (s.val.map Fin.val).sum = _
    rw [← he,Multiset.map_coe,List.map_ofFn]
    exact Fin.sum_ofFn _
  have hv : ∑ i : Fin a, i.val = a*(a-1)/2 := by
    rw [Fin.sum_univ_eq_sum_range (fun i => i),sum_range_id]
  simp only [stairs,sum_add_distrib,h,hv]

theorem staircase (a b r : ℕ) :
    a.factorial * binaryCount a b r ≤ Nat.card (Word (b+a) a (r+a*(a-1)/2)) := by
  let S := {s : Sym (Fin (b+1)) a // binaryWeight s = r}
  choose f hf he using fun s : S => sorted_rows s.val
  have hw (p : Perm (Fin a) × S) :
      ∃ w : Word (b+a) a (r+a*(a-1)/2),
        w.val = List.ofFn (fun i => stairs (f p.2) (p.1 i)) := by
    refine ⟨⟨_,List.length_ofFn,?_,?_⟩,rfl⟩
    · intro x hx
      obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hx
      exact Nat.add_le_add (Nat.le_of_lt_succ (f p.2 (p.1 i)).isLt) (p.1 i).isLt.le
    · rw [stairs_weight (he p.2),p.2.property]
  choose w hw using hw
  have hinj : Function.Injective w := by
    intro p q heq
    have h := congrArg Subtype.val heq
    rw [hw,hw,List.ofFn_inj] at h
    obtain ⟨hσ,hf'⟩ := rank_unique _ _ (stairs_strict (hf p.2)) (stairs_strict (hf q.2))
      p.1 q.1 h
    refine Prod.ext hσ (Subtype.ext (Sym.coe_injective ?_))
    have hfg : f p.2 = f q.2 := by
      funext i
      exact Fin.ext (Nat.add_right_cancel (congrFun hf' i))
    exact (he p.2).symm.trans (by rw [hfg]; exact he q.2)
  have h := Nat.card_le_card_of_injective w hinj
  have hc : Nat.card S = binaryCount a b r := by
    unfold S binaryCount
    rw [Nat.card_eq_fintype_card,Fintype.card_subtype]
  rw [Nat.card_prod,hc,Nat.card_eq_fintype_card,Fintype.card_perm,Fintype.card_fin] at h
  exact h

end FixedRank.OrderedCount
