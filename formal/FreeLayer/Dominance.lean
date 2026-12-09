import FixedRank.GridWeight

/-! Nonzero highest vectors have weakly decreasing weights. The norm
of the lowered vector is the adjacent weight difference times the
norm of the original vector, with both norms squared. -/
namespace FixedRank.FreeLayer
open Radial Radial.Words

theorem form_dominant {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]
    {A : Action d V} (P : A.PositiveForm) {p : Exponent d}
    (f : A.highest p) (hf : f ≠ 0) : Antitone p := by
  let v : V := f.val.val
  have hv : v ≠ 0 := fun h => hf (Subtype.ext (Subtype.ext h))
  have diag (i : Ix d) : A.E i i v = (p i : ℂ) • v := f.val.property i
  intro i j hij
  rcases hij.eq_or_lt with he|hlt
  · exact le_of_eq (congrArg p he.symm)
  have top : A.E i j v = 0 := f.property i j hlt
  have h := A.bracket_apply i j j i v
  rw [top,map_zero,sub_zero,ite_eq_left rfl,ite_eq_left rfl,diag,diag] at h
  have hn := P.nonneg (A.E j i v)
  rw [← P.adjoint i j v (A.E j i v),h,P.sub_right,P.scale,P.scale] at hn
  exact_mod_cast le_of_mul_le_mul_right (sub_nonneg.mp hn) (P.positive v hv)

theorem dominant {a b d : ℕ} {p : Exponent d} (f : (gridAction a b d).highest p)
    (hf : f ≠ 0) : Antitone p :=
  form_dominant (gridForm a b d) f hf

end FixedRank.FreeLayer
