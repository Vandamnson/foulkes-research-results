import TagProduct.Chop
import FixedRank.PackDelete

/-! Setting the pure first variable to zero respects multiplication
of symmetric tensors. This gives a product on the outer increments. -/
namespace FixedRank.FreeLayer
open Finset Radial Radial.Words
noncomputable section
variable {a b c : ℕ} {p q : Exponent 2}

def mark (b : ℕ) (u : Multiset (Shape 2)) : ℕ := u.count (pureRow b 2)

abbrev view (a b : ℕ) (p : Exponent 2) := TagProduct.part (mark b) a b p 0

theorem view_iff (f : HighGrid a b p) :
    view a b p f = 0 ↔ ∀ w, pureRow b 2 ∉ pack w → f.val.val.val w = 0 := by
  change TagProduct.chop (mark b) 0 f.val.val.val = 0 ↔ _
  constructor
  · intro h w hw
    have hh := congrFun h w
    simpa [TagProduct.chop,mark,Multiset.count_eq_zero.mpr hw] using hh
  · intro h
    funext w
    by_cases hw : pureRow b 2 ∈ pack w
    · simp [TagProduct.chop,mark,Multiset.count_eq_zero,hw]
    · simp [TagProduct.chop,h w hw]

theorem view_tensor (f : GridFun a b 2) (g : GridFun c b 2) :
    TagProduct.chop (mark b) 0 (tensorGrid f g) =
      tensorGrid (TagProduct.chop (mark b) 0 f) (TagProduct.chop (mark b) 0 g) := by
  funext w
  simp only [TagProduct.chop,mark,pack_cut (a:=a) (c:=c),Multiset.count_add,
    Nat.add_eq_zero_iff,tensorGrid]
  split_ifs <;> simp_all

theorem view_product (f : HighGrid a b p) (g : HighGrid c b q)
    (hf : view a b p f ≠ 0) (hg : view c b q g ≠ 0) :
    view (a+c) b (p+q) (highProduct f g) ≠ 0 := by
  change TagProduct.chop (mark b) 0 (symGrid (tensorGrid f.val.val.val g.val.val.val)) ≠ 0
  rw [TagProduct.chop_sym,view_tensor]
  exact sym_tensor_ne_zero (TagProduct.chop_invariant _ _ f.val.val.property)
    (TagProduct.chop_invariant _ _ g.val.val.property) hf hg

end
end FixedRank.FreeLayer
