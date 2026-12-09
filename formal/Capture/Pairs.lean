import Allocation.Refinement
import Layers.Positive
import Boundary.Pay

/-! Summing a whole pair profile recovers the exact coefficient of
the product indexed by its occupied tags. Activity is constant on
the profile, so restricting to active pairs leaves this sum intact. -/
namespace FixedRank.Capture
open Allocation Layers Finset
open Radial.Words (ProdLabel prodWt prodLabel_finite fiberSchur)
noncomputable section

variable {T d a b w : ℕ}

theorem pair_value (p : CorePair T d) (t : Shape d) :
    (∑ q : CorePair T d with profile q = profile p, weightTerm t (pairWeight q)) =
      value (rectangles (fun x : ↥(profile p).toFinset => (profile p).count x.val)
        (fun x => pairDeg x.val)) t := by
  classical
  let u := profile p
  let m : ↥u.toFinset → ℕ := fun x => u.count x.val
  let j : ↥u.toFinset → ℕ := fun x => pairDeg x.val
  have hi : Function.Injective (fun v : PairLetter d => (pairTag v,pairWt v)) :=
    fun _ _ h => pairTag_inj (congrArg Prod.fst h) (congrArg Prod.snd h)
  have ho : ∀ z ∈ u, ∀ y : Shape d, mass y = pairDeg z →
      ∃ v : PairLetter d, pairTag v = z ∧ pairWt v = y :=
    fun z _ y h => pairTag_surj z y h
  let e := taggedEquiv pairTag pairWt pairDeg pairWt_mass u hi ho
  let _ := prodLabel_finite m j d
  let _ := Fintype.ofFinite (ProdLabel m j d)
  have hv : (∑ y : ProdLabel m j d, weightTerm t (prodWt m j y)) =
      value (rectangles m j) t := by
    rw [value_rectangles]
    unfold weightTerm fiberSchur
    rw [sum_comm]
    exact sum_congr rfl fun σ _ => signed_count _ _
  refine Eq.trans ?_ hv
  refine sum_bij (fun q hq => e ⟨pairEncode q.1 q.2,(mem_filter.mp hq).2⟩)
    (fun _ _ => mem_univ _) ?_ ?_ ?_
  · intro q hq r hr he
    obtain ⟨h1,h2⟩ := pairEncode_inj (congrArg Subtype.val (e.injective he))
    exact Prod.ext h1 h2
  · intro y _
    let v := e.symm y
    obtain ⟨A,B,he,_,_⟩ := pairEncode_closed p.1 p.2 v.val v.property
    have hf : profile (A,B) = u := (congrArg (Multiset.map pairTag) he).trans v.property
    refine ⟨(A,B),mem_filter.mpr ⟨mem_univ _,hf⟩,?_⟩
    exact (congrArg e (Subtype.ext he : (⟨pairEncode A B,hf⟩ : {s : Multiset (PairLetter d) //
      s.map pairTag = u}) = v)).trans (e.apply_symm_apply y)
  · intro q hq
    let v : {s : Multiset (PairLetter d) // s.map pairTag = u} :=
      ⟨pairEncode q.1 q.2,(mem_filter.mp hq).2⟩
    exact congrArg (weightTerm t) ((pairEncode_sum q.1 q.2).symm.trans
      (taggedEquiv_weight pairTag pairWt pairDeg pairWt_mass u hi ho v))

theorem profile_active {p q : CorePair T d}
    (hp : active a b w (p.1.val.sum 0) p.2.val.card) (he : profile q = profile p) :
    active a b w (q.1.val.sum 0) q.2.val.card :=
  (Boundary.active_closed he).mpr hp

theorem active_pair_value (p : CorePair T d) (t : Shape d)
    (hp : active a b w (p.1.val.sum 0) p.2.val.card) :
    (∑ q ∈ (univ.filter fun q : CorePair T d => active a b w (q.1.val.sum 0) q.2.val.card)
        with profile q = profile p, weightTerm t (pairWeight q)) =
      value (rectangles (fun x : ↥(profile p).toFinset => (profile p).count x.val)
        (fun x => pairDeg x.val)) t := by
  rw [← pair_value p t]
  refine sum_congr ?_ fun _ _ => rfl
  ext q
  simp only [mem_filter,mem_univ,true_and]
  exact and_iff_right_of_imp (profile_active hp)

end
end FixedRank.Capture
