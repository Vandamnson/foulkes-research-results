import FixedRank.Marked
import Mathlib.SetTheory.Cardinal.Finite

/-! Subtract a common offset, delete the resulting zeros and ones, and
encode the remainder by a partition with all parts at least two. -/
namespace FixedRank.Errors
open Multiset
variable {h i : ℕ} {s t : Multiset ℕ}

def residual (h : ℕ) (s : Multiset ℕ) : Multiset ℕ :=
  (s.map (fun i => i-h)).filter (fun i => 2 ≤ i)

def singles (h : ℕ) (s : Multiset ℕ) : ℕ := (s.map (fun i => i-h)).count 1

theorem residual_mem (hi : i ∈ residual h s) : 2 ≤ i :=
  (mem_filter.mp hi).2

private theorem split_low (v : Multiset ℕ) :
    v.filter (fun i => 2 ≤ i) + replicate (v.count 1) 1 + replicate (v.count 0) 0 = v := by
  apply Multiset.ext.mpr
  intro i
  rw [count_add,count_add,count_filter,count_replicate,count_replicate]
  cases i with
  | zero => simp
  | succ i =>
    cases i with
    | zero => simp
    | succ i =>
      have hi : 2 ≤ i.succ.succ := by omega
      rw [ite_eq_left hi]
      simp

private theorem offset_sum (hs : ∀ i ∈ s, h ≤ i) :
    (s.map (fun i => i-h)).sum + h*s.card = s.sum := by
  induction s using Multiset.induction_on with
  | empty => simp
  | cons i s ih =>
    have hi := hs i (mem_cons_self _ _)
    have ht := ih (fun j hj => hs j (mem_cons_of_mem hj))
    rw [map_cons,sum_cons,card_cons,Nat.mul_succ,sum_cons]
    omega

theorem residual_sum (hs : ∀ i ∈ s, h ≤ i) :
    (residual h s).sum + singles h s + h*s.card = s.sum := by
  have he := congrArg Multiset.sum (split_low (s.map (fun i => i-h)))
  simp only [Multiset.sum_add,sum_replicate,nsmul_eq_mul,mul_one,mul_zero,add_zero,Nat.cast_id] at he
  unfold residual singles
  rw [he,offset_sum hs]

theorem restore_shifted (h : ℕ) (s : Multiset ℕ) :
    residual h s + replicate (singles h s) 1 +
      replicate (s.card - (residual h s).card - singles h s) 0 = s.map (fun i => i-h) := by
  have he := split_low (s.map (fun i => i-h))
  have hc := congrArg Multiset.card he
  rw [card_add,card_add,card_replicate,card_replicate,card_map] at hc
  have hz : s.card - (residual h s).card - singles h s = (s.map (fun i => i-h)).count 0 := by
    unfold residual singles
    omega
  rw [hz]
  exact he

theorem restore_scalar (hs : ∀ i ∈ s, h ≤ i) :
    (residual h s + replicate (singles h s) 1 +
      replicate (s.card - (residual h s).card - singles h s) 0).map (fun i => i+h) = s := by
  rw [restore_shifted,map_map]
  exact (Multiset.map_congr rfl (fun i hi => Nat.sub_add_cancel (hs i hi))).trans (map_id' _)

theorem residual_inj (hs : ∀ i ∈ s, h ≤ i) (ht : ∀ i ∈ t, h ≤ i)
    (hcard : s.card = t.card) (hu : singles h s = singles h t)
    (hr : residual h s = residual h t) : s = t := by
  have he := restore_scalar hs
  rw [hr,hu,hcard] at he
  exact he.symm.trans (restore_scalar ht)

abbrev ScalarFiber (h k N u : ℕ) :=
  {s : Multiset ℕ // (∀ i ∈ s, h ≤ i) ∧ s.card = k ∧ s.sum = N ∧ singles h s = u}

noncomputable def scalarEmbedding (h k N u : ℕ) :
    ScalarFiber h k N u ↪ ↥(noOnes (N-u-h*k)) where
  toFun x := by
    let p : (N-u-h*k).Partition := {
      parts := residual h x.val
      parts_pos := fun hv => lt_of_lt_of_le (by decide : 0 < 2) (residual_mem hv)
      parts_sum := by
        have hs := residual_sum x.property.1
        rw [x.property.2.1,x.property.2.2.1,x.property.2.2.2] at hs
        omega }
    refine ⟨p,?_⟩
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, fun _ hi => residual_mem hi⟩
  inj' := by
    intro x y he
    apply Subtype.ext
    refine residual_inj x.property.1 y.property.1
      (x.property.2.1.trans y.property.2.1.symm)
      (x.property.2.2.2.trans y.property.2.2.2.symm) ?_
    exact congrArg (fun p : ↥(noOnes (N-u-h*k)) => p.val.parts) he

theorem scalar_finite (h k N u : ℕ) : Finite (ScalarFiber h k N u) :=
  Finite.of_injective (scalarEmbedding h k N u) (scalarEmbedding h k N u).injective

theorem scalar_card_le (h k N u : ℕ) :
    Nat.card (ScalarFiber h k N u) ≤ noOnesCount (N-u-h*k) := by
  let f := scalarEmbedding h k N u
  exact (Nat.card_le_card_of_injective f f.injective).trans_eq (Nat.card_eq_finsetCard _)

end FixedRank.Errors
