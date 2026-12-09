import FixedRank.MatrixUnits
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Matrix units on the ordinary tensor power, expressed in coordinates. -/
namespace FixedRank.Radial.Words
noncomputable section
open Finset
variable {d : ℕ} {α : Type*}
abbrev Word (α : Type*) (d : ℕ) := α → Ix d
abbrev Space (α : Type*) (d : ℕ) := Word α d → ℂ

variable [DecidableEq α]
def atSite (s : α) (i j : Ix d) : Module.End ℂ (Space α d) where
  toFun f w := if w s = i then f (Function.update w s j) else 0
  map_add' f g := by funext w; by_cases h : w s = i <;> simp [h]
  map_smul' c f := by funext w; by_cases h : w s = i <;> simp [h]

variable [Fintype α]
def E (i j : Ix d) : Module.End ℂ (Space α d) := ∑ s : α, atSite s i j

theorem E_apply (i j : Ix d) (f : Space α d) (w : Word α d) :
    E i j f w = ∑ s, if w s = i then f (Function.update w s j) else 0 := by
  simp only [E,LinearMap.sum_apply,Finset.sum_apply]
  rfl

end
end FixedRank.Radial.Words
