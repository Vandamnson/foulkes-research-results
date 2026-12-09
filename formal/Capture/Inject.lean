import Capture.Count
import Placement.Classes

/-! Inside a target and a fixed finite record, the surviving scalar
partition identifies the entire source profile. -/
namespace FixedRank.Capture
open Allocation Placement Errors Layers Finset
noncomputable section
variable {T d a b g C R : ℕ} {l : Shape (d+2)} {p q : CoreSet T d}
    {hR : T + width d ≤ R} {hV : mass (tail (tail l)) ≤ R}

theorem restore_source (A : Assignment a b g C p l) (B : Assignment a b g C q l)
    (hp : p ∈ reps T d) (hq : q ∈ reps T d) (hv : A.v = B.v)
    (he : record A hR hV = record B hR hV) (hs : scalars A.t = scalars B.t) :
    p = q := by
  obtain ⟨hu,hw,_⟩ := record_eq he
  have hmov : relocated p l A.t A.u = relocated q l B.t B.u := by
    rw [A.split,B.split,hv,hw]
  have ha := low_enough p l (A.removed.erased_card.trans_le A.small)
  have hb := low_enough q l (B.removed.erased_card.trans_le B.small)
  have ht := tags_from_move ha hb hmov hs
  apply reps_inj hp hq
  rw [← A.removed.restore,← B.removed.restore]
  unfold tags at *
  rw [Multiset.map_add,Multiset.map_add,ht,hu]

abbrev fiberOf (A : Assignment a b g C p l) :=
  ScalarFiber (2-A.m) (scalars A.t).card (scalars A.t).sum
    (singles (2-A.m) (scalars A.t))

theorem fiber_member (A : Assignment a b g C p l) (B : Assignment a b g C q l)
    (he : record A hR hV = record B hR hV) :
    (∀ i ∈ scalars B.t, 2 - A.m ≤ i) ∧
      (scalars B.t).card = (scalars A.t).card ∧ (scalars B.t).sum = (scalars A.t).sum ∧
      singles (2-A.m) (scalars B.t) = singles (2-A.m) (scalars A.t) := by
  obtain ⟨_,_,hm,hc,hn,hs⟩ := record_eq he
  refine ⟨?_,hc.symm,hn.symm,?_⟩
  · intro i hi
    exact (Nat.sub_le _ _).trans
      (scalars_lower (B.removed.lower fun w hw => (q.property.2 w hw).1) i hi)
  · rw [hm] at hs ⊢
    exact hs.symm

theorem bucket_card {S : Finset (CoreSet T d)} (hr : ∀ p ∈ S, p ∈ reps T d)
    (A : ∀ p : ↥S, Assignment a b g C p.val l) (x : ↥S) (Q : Finset ↥S)
    (hQ : ∀ y ∈ Q, (A y).v = (A x).v ∧ record (A y) hR hV = record (A x) hR hV) :
    Q.card ≤ Nat.card (fiberOf (A x)) := by
  let f : ↥Q → fiberOf (A x) := fun y =>
    ⟨scalars (A y.val).t, fiber_member (A x) (A y.val) (hQ y.val y.property).2.symm⟩
  have hi : Function.Injective f := by
    intro y z he
    have hy := hQ y.val y.property
    have hz := hQ z.val z.property
    apply Subtype.ext
    apply Subtype.ext
    exact restore_source (A y.val) (A z.val) (hr _ y.val.property) (hr _ z.val.property)
      (hy.1.trans hz.1.symm) (hy.2.trans hz.2.symm) (congrArg Subtype.val he)
  let _ : Finite (fiberOf (A x)) := scalar_finite _ _ _ _
  exact (Nat.card_eq_finsetCard Q).symm.trans_le (Nat.card_le_card_of_injective f hi)

end
end FixedRank.Capture
