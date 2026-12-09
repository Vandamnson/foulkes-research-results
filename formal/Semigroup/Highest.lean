import Semigroup.Product
import Mathlib.LinearAlgebra.Dimension.Finite

/-! Multiplication by a fixed nonzero highest vector has zero kernel
on any highest space with the same inner degree. -/
namespace FixedRank.Radial.Words
open Finset
noncomputable section
variable {a b c d : ℕ} {p q : Exponent d}

theorem sym_tensor_weight {f : invariant a b d} {g : invariant c b d}
    (hf : f ∈ (gridAction a b d).weight p) (hg : g ∈ (gridAction c b d).weight q) :
    (⟨symGrid (tensorGrid f.val g.val),symGrid_mem _⟩ : invariant (a+c) b d) ∈
      (gridAction (a+c) b d).weight (p + q) := by
  intro i
  apply Subtype.ext
  change E i i (symGrid (tensorGrid f.val g.val)) =
    ((p + q) i : ℂ) • symGrid (tensorGrid f.val g.val)
  have h1 : E i i f.val = (p i : ℂ) • f.val := congrArg Subtype.val (hf i)
  have h2 : E i i g.val = (q i : ℂ) • g.val := congrArg Subtype.val (hg i)
  rw [E_symGrid, E_tensorGrid, h1,h2]
  funext w
  simp only [symGrid, tensorGrid, Pi.add_apply, Pi.smul_apply, smul_eq_mul, Int.cast_add, mul_sum]
  refine sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => ?_
  ring

abbrev HighGrid (a b : ℕ) (p : Exponent d) := (gridAction a b d).highest p

def highProduct (f : HighGrid a b p) (g : HighGrid c b q) : HighGrid (a+c) b (p+q) := by
  refine ⟨⟨⟨_,symGrid_mem _⟩,sym_tensor_weight f.val.property g.val.property⟩,?_⟩
  intro i j hij
  apply Subtype.ext
  change E i j (symGrid (tensorGrid f.val.val.val g.val.val.val)) = 0
  have h1 : E i j f.val.val.val = 0 := congrArg Subtype.val (f.property i j hij)
  have h2 : E i j g.val.val.val = 0 := congrArg Subtype.val (g.property i j hij)
  rw [E_symGrid, E_tensorGrid, h1, h2]
  have he : tensorGrid (0 : GridFun a b d) g.val.val.val +
      tensorGrid f.val.val.val (0 : GridFun c b d) = 0 := by
    funext w
    simp [tensorGrid]
  rw [he,symGrid_zero]

def multiplyHigh (a : ℕ) (p : Exponent d) (g : HighGrid c b q) :
    HighGrid a b p →ₗ[ℂ] HighGrid (a+c) b (p+q) where
  toFun f := highProduct f g
  map_add' f h := by
    apply Subtype.ext
    apply Subtype.ext
    apply Subtype.ext
    funext w
    change symGrid (tensorGrid (f.val.val.val + h.val.val.val) g.val.val.val) w =
      symGrid (tensorGrid f.val.val.val g.val.val.val) w +
      symGrid (tensorGrid h.val.val.val g.val.val.val) w
    simp only [symGrid,tensorGrid,Pi.add_apply,add_mul,sum_add_distrib]
  map_smul' z f := by
    apply Subtype.ext
    apply Subtype.ext
    apply Subtype.ext
    funext w
    change symGrid (tensorGrid (z • f.val.val.val) g.val.val.val) w =
      z * symGrid (tensorGrid f.val.val.val g.val.val.val) w
    simp only [symGrid,tensorGrid,Pi.smul_apply,smul_eq_mul,mul_sum,mul_assoc]

theorem high_val_ne {f : HighGrid a b p} (hf : f ≠ 0) : f.val.val.val ≠ 0 :=
  fun h => hf (Subtype.ext (Subtype.ext (Subtype.ext h)))

theorem multiplyHigh_injective (a : ℕ) (p : Exponent d) {g : HighGrid c b q} (hg : g ≠ 0) :
    Function.Injective (multiplyHigh a p g) := by
  intro f h he
  have he' := congrArg (fun z : HighGrid (a+c) b (p+q) => z.val.val.val) he
  change symGrid (tensorGrid f.val.val.val g.val.val.val) =
    symGrid (tensorGrid h.val.val.val g.val.val.val) at he'
  apply Subtype.ext
  apply Subtype.ext
  apply Subtype.ext
  apply sub_eq_zero.mp
  by_contra hn
  apply sym_tensor_ne_zero ((invariant a b d).sub_mem f.val.val.property h.val.val.property)
    g.val.val.property hn (high_val_ne hg)
  funext w
  have hw := congrFun he' w
  simp only [symGrid, tensorGrid, Pi.sub_apply, sub_mul, sum_sub_distrib, Pi.zero_apply]
  exact sub_eq_zero.mpr hw

theorem add_highest {l m : Shape d} (hl : IsShape a b l) (hm : IsShape c b m)
    (hg : 0 < coeff c b m) : coeff a b l ≤ coeff (a+c) b (l+m) := by
  have hlm : IsShape (a+c) b (l+m) := by
    refine ⟨fun i j hij => Nat.add_le_add (hl.1 hij) (hm.1 hij), ?_⟩
    simp only [Pi.add_apply, sum_add_distrib, hl.2, hm.2, Nat.add_mul]
  rw [grid_highest_coeff _ _ _ hm] at hg
  rw [grid_highest_coeff _ _ _ hl,grid_highest_coeff _ _ _ hlm]
  let p : Exponent d := fun i => l i
  let q : Exponent d := fun i => m i
  have hq : 0 < Module.finrank ℂ (HighGrid c b q) := by exact_mod_cast hg
  have : Nontrivial (HighGrid c b q) := Module.nontrivial_of_finrank_pos hq
  obtain ⟨g,hg'⟩ := exists_ne (0 : HighGrid c b q)
  have he : (fun i => ((l+m) i : ℤ)) = p+q := by funext i; simp [p,q]
  rw [he]
  exact Int.ofNat_le.mpr (LinearMap.finrank_le_finrank_of_injective
    (multiplyHigh_injective a p hg'))

end
end FixedRank.Radial.Words
