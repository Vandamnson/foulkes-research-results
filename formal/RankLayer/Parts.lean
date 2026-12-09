import Semigroup.Highest

/-! Decompose a grid function according to a statistic of its packing.
Projection commutes with symmetrization in every rank. -/
namespace FixedRank.RankLayer
open Finset Radial Radial.Words
noncomputable section
variable {a b d : ℕ} {ι : Type*} [DecidableEq ι]
  (t : Multiset (Shape d) → ι)

def chop (i : ι) (f : GridFun a b d) : GridFun a b d :=
  fun w => if t (pack w) = i then f w else 0

def part (a b : ℕ) (p : Exponent d) (i : ι) : HighGrid a b p →ₗ[ℂ] GridFun a b d where
  toFun v := chop t i v.val.val.val
  map_add' v w := by
    funext g
    change chop t i (v.val.val.val + w.val.val.val) g = _
    by_cases h : t (pack g) = i <;> simp [chop,h]
  map_smul' z v := by
    funext g
    change chop t i (z • v.val.val.val) g = _
    by_cases h : t (pack g) = i <;> simp [chop,h]

theorem chop_invariant (i : ι) {f : GridFun a b d} (hf : f ∈ invariant a b d) :
    chop t i f ∈ invariant a b d := by
  intro w v he
  rw [chop,chop,he,invariant_iff.mp hf w v he]

theorem chop_sym (i : ι) (f : GridFun a b d) :
    chop t i (symGrid f) = symGrid (chop t i f) := by
  funext w
  by_cases h : t (pack w) = i <;> simp [chop,symGrid,pack_perm,h]

end
end FixedRank.RankLayer
