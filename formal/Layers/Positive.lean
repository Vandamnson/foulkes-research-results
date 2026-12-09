import Layers.Gap
import Layers.PairTags
import Layers.Tagged

/-! Group by charge and homogeneous degree of each letter. Every
resulting fiber is a full product of complete plethysms. -/
namespace FixedRank.Layers
open Finset Radial.Words
noncomputable section
variable {T d : ℕ}

def profile (p : CorePair T d) := (pairEncode p.1 p.2).map pairTag

theorem product_nonneg {ι : Type} [Fintype ι] [DecidableEq ι]
    (m j : ι → ℕ) (μ : Shape d) (hl : Antitone μ) [Fintype (ProdLabel m j d)] :
    0 ≤ ∑ y : ProdLabel m j d, weightTerm μ (prodWt m j y) := by
  unfold weightTerm
  rw [sum_comm]
  simp_rw [signed_count]
  exact prod_schur_nonneg m j μ hl

theorem closed_nonneg (S : Finset (CorePair T d))
    (hS : ∀ p ∈ S, ∀ q, profile q = profile p → q ∈ S)
    (μ : Shape d) (hl : Antitone μ) :
    0 ≤ ∑ p ∈ S, weightTerm μ (pairWeight p) := by
  classical
  have hmp : ∀ p ∈ S, profile p ∈ S.image profile := fun p hp => mem_image_of_mem _ hp
  rw [← sum_fiberwise_of_maps_to hmp]
  apply sum_nonneg
  intro u hu
  obtain ⟨p,hp,hpu⟩ := mem_image.mp hu
  let m : ↥u.toFinset → ℕ := fun t => u.count t.val
  let j : ↥u.toFinset → ℕ := fun t => pairDeg t.val
  have hi : Function.Injective (fun v : PairLetter d => (pairTag v,pairWt v)) :=
    fun _ _ h => pairTag_inj (congrArg Prod.fst h) (congrArg Prod.snd h)
  have ho : ∀ t ∈ u, ∀ y : Shape d, mass y = pairDeg t →
      ∃ v : PairLetter d, pairTag v = t ∧ pairWt v = y :=
    fun t _ y h => pairTag_surj t y h
  let e := taggedEquiv pairTag pairWt pairDeg pairWt_mass u hi ho
  let _ := prodLabel_finite m j d
  let _ := Fintype.ofFinite (ProdLabel m j d)
  refine le_of_le_of_eq (product_nonneg m j μ hl) (Eq.symm ?_)
  refine sum_bij (fun q hq => e ⟨pairEncode q.1 q.2,(mem_filter.mp hq).2⟩)
    (fun _ _ => mem_univ _) ?_ ?_ ?_
  · intro q hq r hr he
    obtain ⟨h1,h2⟩ := pairEncode_inj (congrArg Subtype.val (e.injective he))
    exact Prod.ext h1 h2
  · intro y _
    let v := e.symm y
    obtain ⟨A,B,he,_,_⟩ := pairEncode_closed p.1 p.2 v.val (v.property.trans hpu.symm)
    have hf : profile (A,B) = u := (congrArg (Multiset.map pairTag) he).trans v.property
    refine ⟨(A,B),mem_filter.mpr ⟨hS p hp (A,B) (hf.trans hpu.symm),hf⟩,?_⟩
    exact (congrArg e (Subtype.ext he : (⟨pairEncode A B,hf⟩ : {s : Multiset (PairLetter d) //
      s.map pairTag = u}) = v)).trans (e.apply_symm_apply y)
  · intro q hq
    let v : {s : Multiset (PairLetter d) // s.map pairTag = u} :=
      ⟨pairEncode q.1 q.2,(mem_filter.mp hq).2⟩
    exact congrArg (weightTerm μ) ((pairEncode_sum q.1 q.2).symm.trans
      (taggedEquiv_weight pairTag pairWt pairDeg pairWt_mass u hi ho v))

theorem interior_compare {a b : ℕ} {l : Shape (d+2)} (ha : 1 ≤ a) (hab : a < b)
    (hl : Antitone l) (ht : mass (tail l) ≤ 2*a+1) (hu : mass (tail l) + l 2 ≤ 2*a+2) :
    Compare a b l := by
  unfold Compare
  rw [← sub_nonneg,interior_gap ha hab hl ht hu,← sum_filter]
  apply closed_nonneg
  · intro p hp q he
    obtain ⟨A,B,he',ha',hb'⟩ := pairEncode_closed p.1 p.2 (pairEncode q.1 q.2) he
    obtain ⟨hA,hB⟩ := pairEncode_inj he'
    apply mem_filter.mpr
    refine ⟨mem_univ _,?_⟩
    rw [← hA,← hB,ha',hb']
    exact (mem_filter.mp hp).2
  · exact fun _ _ h => hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr h))

end
end FixedRank.Layers
