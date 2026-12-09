import RankLayer.Range
import CapSlice.Restore

/-! Two lower bounds for the dimension of an outer increment. -/
namespace FixedRank.RankLayer
open Radial Radial.Words Module
noncomputable section
variable {a b c m n d : ℕ} {p q : Exponent d}

theorem transport (F : HighGrid a b p →ₗ[ℂ] HighGrid m n q)
    (h : ∀ f, view a b p f ≠ 0 → view m n q (F f) ≠ 0) :
    dim a b p ≤ dim m n q := by
  let _ : AddCommGroup ↥(HighGrid a b p) := Module.addCommMonoidToAddCommGroup ℂ
  let G := (view m n q).comp F
  have hk : LinearMap.ker G ≤ LinearMap.ker (view a b p) := by
    intro f hf
    exact LinearMap.mem_ker.mpr (Classical.byContradiction fun hn => h f hn hf)
  have hs := LinearMap.finrank_range_add_finrank_ker (K:=ℂ)
    (V:=↥(HighGrid a b p)) (V₂:=GridFun a b d) (view a b p)
  have ht := LinearMap.finrank_range_add_finrank_ker (K:=ℂ)
    (V:=↥(HighGrid a b p)) (V₂:=GridFun m n d) G
  have h₁ := Submodule.finrank_mono hk
  have hr : LinearMap.range G ≤ LinearMap.range (view m n q) := by
    rintro x ⟨f,rfl⟩
    exact ⟨F f,rfl⟩
  apply le_trans _ (Submodule.finrank_mono hr)
  unfold dim
  omega

theorem witness (h : 0 < dim a b p) : ∃ f, view a b p f ≠ 0 := by
  by_contra! hn
  have hz : view a b p = 0 := LinearMap.ext fun f => hn f
  unfold dim at h
  rw [hz,LinearMap.range_zero,finrank_bot] at h
  exact Nat.lt_irrefl _ h

theorem multiply (h : 0 < dim c b q) :
    dim a b p ≤ dim (a+c) b (p+q) := by
  obtain ⟨g,hg⟩ := witness h
  exact transport (multiplyHigh a p g) (fun f hf => view_product f g hf hg)

def extend (a b : ℕ) (p : Exponent d) :
    HighGrid a b p →ₗ[ℂ] HighGrid a (b+1) (CapSlice.shift a p) where
  toFun f := ⟨⟨⟨CapSlice.restore f.val.val.val,CapSlice.restore_invariant _⟩,
    CapSlice.restore_weight p _ f.val.property⟩,fun i j hij =>
    Subtype.ext (CapSlice.restore_highest _ f.val.val.property i j hij
      (congrArg Subtype.val (f.property i j hij)))⟩
  map_add' _ _ := Subtype.ext (Subtype.ext (Subtype.ext (map_add CapSlice.restore _ _)))
  map_smul' z _ := Subtype.ext (Subtype.ext (Subtype.ext (map_smul CapSlice.restore z _)))

theorem pad_missing (w : Grid a b d) (h : pureRow b d ∉ pack w) :
    pureRow (b+1) d ∉ pack (CapSlice.padGrid w) := by
  intro hn
  obtain ⟨i,hi,he⟩ := Multiset.mem_map.mp hn
  apply h
  refine Multiset.mem_map.mpr ⟨i,hi,?_⟩
  funext j
  have hj := congrFun he j
  rw [CapSlice.row_pad,pureRow_apply] at hj
  rw [pureRow_apply]
  split_ifs at hj ⊢ <;> omega

theorem raise_degree (a b : ℕ) (p : Exponent d) :
    dim a b p ≤ dim a (b+1) (CapSlice.shift a p) := by
  apply transport (extend a b p)
  intro f hf he
  apply hf
  refine (view_iff f).mpr fun w hw => ?_
  have hh := (view_iff _).mp he _ (pad_missing w hw)
  change CapSlice.restore f.val.val.val (CapSlice.padGrid w) = 0 at hh
  rw [CapSlice.restore_apply _ f.val.val.property] at hh
  exact (mul_eq_zero.mp hh).resolve_left (CapSlice.factor_ne _)

end
end FixedRank.RankLayer
