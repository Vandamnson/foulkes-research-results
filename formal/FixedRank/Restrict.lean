import FixedRank.MatrixUnits

/-! Restrict a matrix-unit action and its positive form to any
submodule preserved by all the matrix units. -/
namespace FixedRank.Radial.Action
noncomputable section
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]
  (A : Action d V) (U : Submodule ℂ V)
  (hU : ∀ i j v, v ∈ U → A.E i j v ∈ U)

def onSub : Action d U where
  E i j := (A.E i j).restrict (hU i j)
  bracket i j k l := by
    apply LinearMap.ext
    intro v
    apply Subtype.ext
    have h := LinearMap.congr_fun (A.bracket i j k l) (v : V)
    split_ifs at h ⊢ <;> exact h

def onSubForm (P : A.PositiveForm) : (A.onSub U hU).PositiveForm where
  B x y := P.B x y
  symm x y := P.symm x y
  add x y z := P.add x y z
  scale x y n := P.scale x y n
  positive x h := P.positive x (fun hz => h (Subtype.ext hz))
  adjoint i j x y := P.adjoint i j x y

end
end FixedRank.Radial.Action
