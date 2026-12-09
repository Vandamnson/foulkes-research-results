import Semigroup.Highest

/-! Decompose a grid function according to a statistic of its packing.
If the statistic ignores a binary factor, projection to each part
commutes with multiplication by that factor and with symmetrization. -/
namespace FixedRank.TagProduct
open Finset Radial Radial.Words
noncomputable section
variable {a b c : ℕ} {p q : Exponent 2} {ι : Type*} [DecidableEq ι]
  (t : Multiset (Shape 2) → ι)

def chop (i : ι) (f : GridFun a b 2) : GridFun a b 2 :=
  fun w => if t (pack w) = i then f w else 0

def part (a b : ℕ) (p : Exponent 2) (i : ι) : HighGrid a b p →ₗ[ℂ] GridFun a b 2 where
  toFun v := chop t i v.val.val.val
  map_add' v w := by
    funext g
    change chop t i (v.val.val.val + w.val.val.val) g = _
    by_cases h : t (pack g) = i <;> simp [chop,h]
  map_smul' z v := by
    funext g
    change chop t i (z • v.val.val.val) g = _
    by_cases h : t (pack g) = i <;> simp [chop,h]

theorem chop_invariant (i : ι) {f : GridFun a b 2} (hf : f ∈ invariant a b 2) :
    chop t i f ∈ invariant a b 2 := by
  intro w v he
  rw [chop,chop,he,invariant_iff.mp hf w v he]

theorem chop_sym (i : ι) (f : GridFun a b 2) :
    chop t i (symGrid f) = symGrid (chop t i f) := by
  funext w
  by_cases h : t (pack w) = i <;> simp [chop,symGrid,pack_perm,h]

theorem binary_support {p : Exponent 2} (hp : p 2 = 0) (v : HighGrid a b p)
    (w : Grid a b 2) (hw : v.val.val.val w ≠ 0) : (pack w).sum 2 = 0 := by
  have h := (grid_weight_iff p v.val.val).mp v.val.property w
  have hl : labelCondition a b p (pack w) := Classical.byContradiction fun he => hw (h he)
  exact_mod_cast (hl.2.2 2).trans hp

theorem chop_tensor (ht : ∀ s u : Multiset (Shape 2), s.sum 2 = 0 → t (s+u) = t u)
    (i : ι) (hp : p 2 = 0) (v : HighGrid a b p) (f : GridFun c b 2) :
    chop t i (tensorGrid v.val.val.val f) = tensorGrid v.val.val.val (chop t i f) := by
  funext w
  by_cases hv : v.val.val.val (cut (a:=a) (c:=c) w).1 = 0
  · simp [chop,tensorGrid,hv]
  · have h := binary_support hp v _ hv
    rw [chop,pack_cut (a:=a) (c:=c),ht _ _ h]
    simp only [tensorGrid,chop,mul_ite,mul_zero]

theorem part_zero (ht : ∀ s u : Multiset (Shape 2), s.sum 2 = 0 → t (s+u) = t u)
    (hp : p 2 = 0) (g : HighGrid c b q) (v : HighGrid a b p) (i : ι) :
    part t (a+c) b (p+q) i (multiplyHigh a p g v) = 0 ↔
      part t c b q i g = 0 ∨ v = 0 := by
  change chop t i (symGrid (tensorGrid v.val.val.val g.val.val.val)) = 0 ↔
    chop t i g.val.val.val = 0 ∨ v = 0
  rw [chop_sym,chop_tensor t ht i hp v]
  constructor
  · intro h
    by_contra! hn
    exact sym_tensor_ne_zero v.val.val.property (chop_invariant t i g.val.val.property)
      (high_val_ne hn.2) hn.1 h
  · rintro (h|rfl)
    · rw [h]
      funext w
      simp [symGrid,tensorGrid]
    · change symGrid (tensorGrid (0 : GridFun a b 2) _) = _
      funext w
      simp [symGrid,tensorGrid]

theorem separates (g : HighGrid c b q)
    (h : ∀ i ∈ univ.image (fun w : Grid c b 2 => t (pack w)), part t c b q i g = 0) :
    g = 0 := by
  apply Subtype.ext
  apply Subtype.ext
  apply Subtype.ext
  funext w
  have he := congrFun (h _ (mem_image_of_mem _ (mem_univ w))) w
  change chop t (t (pack w)) g.val.val.val w = 0 at he
  rw [chop,ite_eq_left rfl] at he; exact he

end
end FixedRank.TagProduct
