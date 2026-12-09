import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.List.Rotate
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Turn a bounded composition into a binary highest-weight path by
cutting at a minimum of its running height and adding four entries. -/
namespace FixedRank.BinaryBridge
open Finset

def height (d : ℕ) (w : List ℕ) : ℤ := (w.length:ℤ)*d - 2*(w.sum:ℤ)

theorem height_add (d : ℕ) (u v : List ℕ) :
    height d (u++v) = height d u + height d v := by
  unfold height
  rw [List.length_append,List.sum_append,Nat.cast_add,Nat.cast_add]
  ring

theorem height_head (d x : ℕ) (w : List ℕ) :
    height d (x::w) = (d:ℤ)-2*x+height d w := by
  unfold height
  rw [List.length_cons,List.sum_cons,Nat.cast_add_one,Nat.cast_add]
  ring

def runs (d : ℕ) (H : ℤ) : List ℕ → Prop
  | [] => True
  | x::w => x ≤ d ∧ (x:ℤ) ≤ H ∧ runs d (H+d-2*x) w

theorem runs_add (d : ℕ) (H : ℤ) (u v : List ℕ) :
    runs d H (u++v) ↔ runs d H u ∧ runs d (H+height d u) v := by
  induction u generalizing H with
  | nil => simp [runs,height]
  | cons x w ih =>
    rw [List.cons_append,runs,runs,ih,height_head,
      show H+((d:ℤ)-2*x+height d w) = H+d-2*x+height d w by ring]
    simp only [and_assoc]

theorem runs_buffer {d : ℕ} {H : ℤ} {w : List ℕ} (hw : ∀ x ∈ w, x ≤ d)
    (hp : ∀ u v : List ℕ, u++v=w → (d:ℤ) ≤ H+height d u) : runs d H w := by
  induction w generalizing H with
  | nil => exact trivial
  | cons x w ih =>
    have hx := hw x List.mem_cons_self
    have h0 := hp [] (x::w) rfl
    simp [height] at h0
    refine ⟨hx,by omega,ih (fun y hy => hw y (List.mem_cons_of_mem x hy)) ?_⟩
    intro u v he
    have h := hp (x::u) v (by rw [List.cons_append,he])
    rw [height_head] at h
    omega

theorem rotate_up {d : ℕ} (w : List ℕ) (hw : 0 ≤ height d w) :
    ∃ u v : List ℕ, u++v=w ∧ ∀ p q : List ℕ, p++q=v++u → 0 ≤ height d p := by
  obtain ⟨k,_,hk⟩ := exists_min_image (range (w.length+1))
    (fun i => height d (w.take i)) (nonempty_range_iff.mpr (by omega))
  let u := w.take k
  let v := w.drop k
  have h : u++v=w := List.take_append_drop _ _
  have hmin (p q : List ℕ) (he : p++q=w) : height d u ≤ height d p := by
    have hp : p.length < w.length+1 := by rw [← he,List.length_append]; omega
    have hh := hk p.length (mem_range.mpr hp)
    change height d u ≤ height d (w.take p.length) at hh
    rwa [← he,List.take_left] at hh
  refine ⟨u,v,h,?_⟩
  intro p q he
  rcases List.append_eq_append_iff.mp he with ⟨t,he',_⟩ | ⟨t,he',heq⟩
  · have h1 := hmin (u++p) t (by rw [List.append_assoc,← he',h])
    rw [height_add] at h1
    omega
  · have h1 := hmin t (q++v) (by rw [← List.append_assoc,← heq,h])
    rw [← h,height_add] at hw
    rw [he',height_add]
    omega

theorem buffered_path {d j : ℕ} (w : List ℕ) (hcap : ∀ x ∈ w, x ≤ d)
    (hw : 0 ≤ height d w) (hs : w.sum ≤ j) (hj : j ≤ w.sum+2*d) :
    ∃ u v : List ℕ, u++v=w ∧
      let k := j-w.sum
      let z := (0::(v++u)) ++ [0,min k d,k-d]
      z.length=w.length+4 ∧ z.sum=j ∧ runs d 0 z := by
  obtain ⟨u,v,h,hp⟩ := rotate_up w hw
  have hperm : (v++u).Perm w := by rw [← h]; exact List.perm_append_comm
  have hs' : (v++u).sum = w.sum := hperm.sum_eq
  have hl' : (v++u).length = w.length := hperm.length_eq
  have hvu : 0 ≤ height d (v++u) := by
    unfold height at *
    rwa [hs',hl']
  have hgood : runs d d (v++u) := runs_buffer
    (fun x hx => hcap x (hperm.mem_iff.mp hx))
    (fun p q he => le_add_of_nonneg_right (hp p q he))
  refine ⟨u,v,h,?_⟩
  dsimp only
  refine ⟨by simp only [List.length_append,List.length_cons,List.length_nil] at hl' ⊢; omega,?_,?_⟩
  · rw [List.sum_append,List.sum_cons,hs']
    simp only [List.sum_cons,List.sum_nil]
    omega
  · rw [List.cons_append,runs,runs_add]
    simp only [Nat.cast_zero,mul_zero,zero_add,sub_zero,runs]
    refine ⟨by omega,by omega,hgood,?_⟩
    refine ⟨?_,?_,?_,?_,?_,?_,trivial⟩ <;> omega

abbrev Word (d n j : ℕ) := {w : List ℕ // w.length=n ∧ (∀ x ∈ w, x ≤ d) ∧ w.sum=j}
abbrev Path (d n j : ℕ) := {w : Word d n j // runs d 0 w.val}

def entry {d n j : ℕ} (w : Word d n j) (i : Fin n) : Fin (d+1) :=
  have hi : i.val < w.val.length := i.isLt.trans_eq w.property.1.symm
  ⟨w.val[i.val], Nat.lt_succ_of_le (w.property.2.1 _ (List.getElem_mem hi))⟩

theorem entry_injective (d n j : ℕ) : Function.Injective (@entry d n j) := by
  intro v w he
  apply Subtype.ext
  apply List.ext_getElem (v.property.1.trans w.property.1.symm)
  intro i hi _
  exact congrArg Fin.val (congrFun he ⟨i,hi.trans_eq v.property.1⟩)

instance wordFinite (d n j : ℕ) : Finite (Word d n j) :=
  Finite.of_injective _ (entry_injective d n j)

theorem runs_cap {d : ℕ} {H : ℤ} {w : List ℕ} (h : runs d H w) : ∀ x ∈ w, x ≤ d := by
  induction w generalizing H with
  | nil => simp
  | cons y w ih =>
    rw [runs] at h
    exact List.forall_mem_cons.mpr ⟨h.1,ih h.2.2⟩

def undo (n i : ℕ) (z : List ℕ) : List ℕ :=
  let v := z.tail.take n
  v.drop i ++ v.take i

theorem encode_path {d n j r : ℕ} (h : 2*j ≤ n*d) (hj : j ≤ r) (hr : r ≤ j+2*d)
    (w : Word d n j) :
    ∃ y : Fin (n+1) × Path d (n+4) r, undo n y.1 y.2.val.val = w.val := by
  have hw : 0 ≤ height d w.val := by
    unfold height
    rw [w.property.1,w.property.2.2,sub_nonneg]
    exact_mod_cast h
  obtain ⟨u,v,he,hh⟩ := buffered_path w.val w.property.2.1 hw
    (w.property.2.2.le.trans hj) (by rw [w.property.2.2]; exact hr)
  dsimp only at hh
  obtain ⟨hl,hs,hrun⟩ := hh
  rw [w.property.1] at hl
  have hv : v.length+u.length=n := by
    have h' := congrArg List.length he
    rw [List.length_append,w.property.1] at h'
    omega
  refine ⟨(⟨v.length,by omega⟩,⟨⟨_,hl,runs_cap hrun,hs⟩,hrun⟩),?_⟩
  have hv' : (v++u).length = n := by rw [List.length_append,hv]
  simp only [undo,List.cons_append,List.tail_cons,List.take_left'
    hv',List.drop_left,List.take_left,he]

theorem path_count {d n j r : ℕ} (h : 2*j ≤ n*d) (hj : j ≤ r) (hr : r ≤ j+2*d) :
    Nat.card (Word d n j) ≤ (n+1)*Nat.card (Path d (n+4) r) := by
  choose f hf using encode_path h hj hr
  have hinj : Function.Injective f := by
    intro x y he
    apply Subtype.ext
    rw [← hf x,← hf y,he]
  simpa only [Nat.card_prod,Nat.card_fin] using Nat.card_le_card_of_injective f hinj

end FixedRank.BinaryBridge
