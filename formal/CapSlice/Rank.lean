import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import CapSlice.Detect
import CapSlice.Divide
import CapSlice.Probe

/-! Only the observation of one row consisting entirely of the second
letter is needed to bound the cost of increasing the degree cap. -/
namespace FixedRank.CapSlice
open Radial Radial.Words Module
noncomputable section
variable {a b d : ℕ}

theorem kernel_vanish {p : Exponent (d+1)}
    (f : LinearMap.ker (probe a (b+1) p)) :
    ∀ w i, row w i 0 = 0 → f.val.val.val.val w = 0 := by
  apply detect _ f.val.val.val.property _ (probe_zero f.val f.property)
  intro i j hij
  exact congrArg Subtype.val (f.val.property i j hij)

def divide (a b : ℕ) (p : Exponent (d+1)) :
    LinearMap.ker (probe a (b+1) (shift (a+1) p)) →ₗ[ℂ]
      (gridAction (a+1) b (d+1)).highest p where
  toFun f := ⟨⟨⟨cut f.val.val.val.val,cut_invariant _ f.val.val.val.property⟩,
    cut_weight p _ f.val.val.property⟩,fun i j hij =>
    Subtype.ext (cut_highest _ f.val.val.val.property (kernel_vanish f) i j hij
      (congrArg Subtype.val (f.val.property i j hij)))⟩
  map_add' _ _ := Subtype.ext (Subtype.ext (Subtype.ext (map_add cut _ _)))
  map_smul' c _ := Subtype.ext (Subtype.ext (Subtype.ext (map_smul cut c _)))

theorem divide_injective (a b : ℕ) (p : Exponent (d+1)) :
    Function.Injective (divide a b p) := by
  let _ : AddCommGroup ↥(LinearMap.ker (probe a (b+1) (shift (a+1) p))) :=
    Module.addCommMonoidToAddCommGroup ℂ
  let _ : AddCommGroup ↥((gridAction (a+1) b (d+1)).highest p) :=
    Module.addCommMonoidToAddCommGroup ℂ
  intro x y h
  apply sub_eq_zero.mp
  let f := x - y
  have hf : divide a b p f = 0 := by rw [show f = x - y from rfl,map_sub,h,sub_self]
  apply Subtype.ext
  apply Subtype.ext
  apply Subtype.ext
  apply Subtype.ext
  exact cut_faithful _ f.val.val.val.property (kernel_vanish f)
    (congrArg (fun x : (gridAction (a+1) b (d+1)).highest p => x.val.val.val) hf)


theorem probe_rank (a b : ℕ) (p : Exponent (d+1)) :
    finrank ℂ ((gridAction (a+1) b (d+1)).highest p) =
      finrank ℂ (LinearMap.range (probe a b p)) +
      finrank ℂ (LinearMap.ker (probe a b p)) := by
  let _ : AddCommGroup ↥((gridAction (a+1) b (d+1)).highest p) :=
    Module.addCommMonoidToAddCommGroup ℂ
  let _ : AddCommGroup ↥((gridAction a b (d+1)).weight (residual b p)) :=
    Module.addCommMonoidToAddCommGroup ℂ
  exact (LinearMap.finrank_range_add_finrank_ker (K:=ℂ)
    (V:=↥((gridAction (a+1) b (d+1)).highest p))
    (V₂:=↥((gridAction a b (d+1)).weight (residual b p))) (probe a b p)).symm

end
end FixedRank.CapSlice
