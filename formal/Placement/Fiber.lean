import Placement.Tags
import Layers.Positive

/-! A fixed profile leaves an unrestricted complete plethysm for
each occupied tag. The head weight is constant on the whole fiber. -/
namespace FixedRank.Placement
open Layers Radial.Words Finset
noncomputable section

variable {T d : ℕ} {u : Multiset (ℕ × ℕ)}

abbrev tagMult (u : Multiset (ℕ × ℕ)) (t : ↥u.toFinset) : ℕ := u.count t.val

abbrev tagDegree (u : Multiset (ℕ × ℕ)) (t : ↥u.toFinset) : ℕ := t.val.2

theorem fiber_sum {R : Type*} [AddCommMonoid R]
    (p : Core T T (d+2)) (hp : tags p.val = u)
    [Fintype (ProdLabel (tagMult u) (tagDegree u) d)] (F : Shape d → R) :
    (∑ s : Core T T (d+2) with tags s.val = u, F (tail s.val.sum)) =
      ∑ y : ProdLabel (tagMult u) (tagDegree u) d,
        F (prodWt (tagMult u) (tagDegree u) y) := by
  have ht : ∀ v : Shape (d+1), mass (tail v) = (tag v).2 := fun _ => rfl
  have hi : Function.Injective (fun v : Shape (d+1) => (tag v,tail v)) :=
    fun _ _ h => tag_inj (congrArg Prod.fst h) (congrArg Prod.snd h)
  have ho : ∀ t ∈ u, ∀ y : Shape d, mass y = t.2 →
      ∃ v : Shape (d+1), tag v = t ∧ tail v = y :=
    fun t _ y h => tag_surj t y h
  let e := taggedEquiv tag tail Prod.snd ht u hi ho
  refine sum_bij (fun s hs => e ⟨s.val,(mem_filter.mp hs).2⟩)
    (fun _ _ => mem_univ _) ?_ ?_ ?_
  · intro s hs r hr he
    exact Subtype.ext (congrArg (fun w : {w : Multiset (Shape (d+1)) // w.map tag = u} => w.val) (e.injective he))
  · intro y _
    let v := e.symm y
    let s : Core T T (d+2) := ⟨v.val, core_of_tags p (show tags v.val = tags p.val from
      v.property.trans hp.symm)⟩
    have hs : tags s.val = u := v.property
    refine ⟨s,mem_filter.mpr ⟨mem_univ _,hs⟩,?_⟩
    exact e.apply_symm_apply y
  · intro s hs
    let v : {w : Multiset (Shape (d+1)) // w.map tag = u} := ⟨s.val,(mem_filter.mp hs).2⟩
    exact congrArg F ((tail_sum s.val).symm.trans
      (taggedEquiv_weight tag tail Prod.snd ht u hi ho v))

theorem fiber_full_sum {R : Type*} [AddCommMonoid R]
    (p : Core T T (d+2)) (hp : tags p.val = u)
    [Fintype (ProdLabel (tagMult u) (tagDegree u) d)] (F : Shape (d+1) → R) :
    (∑ s : Core T T (d+2) with tags s.val = u, F s.val.sum) =
      ∑ y : ProdLabel (tagMult u) (tagDegree u) d,
        F (Fin.cons (p.val.sum 0) (prodWt (tagMult u) (tagDegree u) y)) := by
  refine Eq.trans ?_ (fiber_sum p hp (fun w => F (Fin.cons (p.val.sum 0) w)))
  refine sum_congr rfl fun s hs => congrArg F ?_
  have hh := tags_heads ((mem_filter.mp hs).2.trans hp.symm)
  funext i
  cases i using Fin.cases with
  | zero => simpa only [Fin.cons_zero] using hh
  | succ i => simp only [Fin.cons_succ,tail]

theorem fiber_weight_nonneg (p : Core T T (d+2)) (hp : tags p.val = u)
    (μ : Shape d) (hl : Antitone μ) :
    0 ≤ ∑ s : Core T T (d+2) with tags s.val = u, weightTerm μ (tail s.val.sum) := by
  let _ := prodLabel_finite (tagMult u) (tagDegree u) d
  let _ := Fintype.ofFinite (ProdLabel (tagMult u) (tagDegree u) d)
  rw [fiber_sum p hp (weightTerm μ)]
  exact product_nonneg (tagMult u) (tagDegree u) μ hl

end
end FixedRank.Placement
