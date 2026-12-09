import Cross.Slice
import Placement.Fiber

/-! Each positive row is tagged by its binary exponent and transverse
degree. Fixing the multiset of tags leaves an unrestricted product of
complete plethysms on the transverse alphabet. -/
namespace FixedRank.Cross
open Thin Placement Layers Radial.Words Finset
noncomputable section
variable {n g d : ℕ}

def profile (p : Pool n g d) := tags (p.val.map Subtype.val)

theorem profile_preserves {p q : Pool n g d} (h : profile p = profile q) :
    p.val.card = q.val.card ∧ posSum p.val 0 = posSum q.val 0 := by
  unfold profile at h
  exact ⟨by simpa only [Multiset.card_map] using tags_card h, tags_heads h⟩

private theorem profile_map (p : Pool n g d) :
    profile p = p.val.map (fun v => tag v.val) := by
  simp only [profile, tags, Multiset.map_map, Function.comp_def]

private theorem pos_lift (z : Pos d g) (y : Shape d)
    (hy : mass y = (tag z.val).2) :
    ∃ v : Pos d g, tag v.val = tag z.val ∧ tail v.val = y := by
  obtain ⟨w,hw,he⟩ := tag_surj (tag z.val) y hy
  have h₀ : w 0 = z.val 0 := congrArg Prod.fst hw
  have h₂ : mass (tail w) = mass (tail z.val) := congrArg Prod.snd hw
  have hm : mass w = mass z.val := by
    rw [mass_tail w, mass_tail z.val, h₀, h₂]
  exact ⟨⟨w, z.property.1.trans_eq h₂.symm, hm.le.trans z.property.2⟩, hw, he⟩

theorem profile_sum (p : Pool n g d) (t : Shape d) (ht : Antitone t) :
    0 ≤ ∑ q : Pool n g d with profile q = profile p, weightTerm t (tail (posSum q.val)) := by
  let τ : Pos d g → ℕ × ℕ := fun v => tag v.val
  let wt : Pos d g → Shape d := fun v => tail v.val
  let u := p.val.map τ
  have hw : ∀ v, mass (wt v) = (τ v).2 := fun _ => rfl
  have hi : Function.Injective (fun v => (τ v, wt v)) := by
    intro v w h
    exact Subtype.ext (tag_inj (congrArg Prod.fst h) (congrArg Prod.snd h))
  have ho : ∀ x ∈ u, ∀ y : Shape d, mass y = x.2 →
      ∃ v : Pos d g, τ v = x ∧ wt v = y := by
    intro x hx
    obtain ⟨z,_,rfl⟩ := Multiset.mem_map.mp hx
    exact pos_lift z
  let e := taggedEquiv τ wt Prod.snd hw u hi ho
  let _ := prodLabel_finite (tagMult u) (tagDegree u) d
  let _ := Fintype.ofFinite (ProdLabel (tagMult u) (tagDegree u) d)
  simp_rw [profile_map]
  refine le_of_le_of_eq (product_nonneg (tagMult u) (tagDegree u) t ht) (Eq.symm ?_)
  refine sum_bij (fun q hq => e ⟨q.val, (mem_filter.mp hq).2⟩)
    (fun _ _ => mem_univ _) ?_ ?_ ?_
  · intro q hq r hr he
    exact Subtype.ext (congrArg (fun v : {v : Multiset (Pos d g) // v.map τ = u} =>
      v.val) (e.injective he))
  · intro y _
    let v := e.symm y
    have hc : v.val.card = p.val.card := by
      simpa only [u, Multiset.card_map] using congrArg Multiset.card v.property
    let q : Pool n g d := ⟨v.val,hc.le.trans p.property⟩
    refine ⟨q,mem_filter.mpr ⟨mem_univ _,v.property⟩,?_⟩
    exact e.apply_symm_apply y
  · intro q hq
    let v : {v : Multiset (Pos d g) // v.map τ = u} := ⟨q.val,(mem_filter.mp hq).2⟩
    have hwq : tail (posSum q.val) = (q.val.map wt).sum := by
      simp only [posSum, ← tail_sum, Multiset.map_map, Function.comp_def, wt]
    exact congrArg (weightTerm t) (hwq.trans (taggedEquiv_weight τ wt Prod.snd hw u hi ho v))

end
end FixedRank.Cross
