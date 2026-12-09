import FixedRank.WeightMaps
import FixedRank.Central
import Mathlib.LinearAlgebra.Trace

/-! The scalar trace identities hold for restrictions to the actual
weight spaces of the action. No spanning or finiteness-of-support
assumption on the family of weights is needed. -/
namespace FixedRank.Radial.Action
open Finset
noncomputable section
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]
variable (A : Action d V) (D : Module.End ℂ V) (hd : ∀ i j, Commute D (A.E i j))

theorem cas_restrict (p : Exponent d) :
    A.onWeight A.C A.C_commute p = ∑ i, ∑ j, A.pair p i j := by
  apply LinearMap.ext
  intro v
  apply Subtype.ext
  change A.C (v : V) = (A.weight p).subtype ((∑ i, ∑ j, A.pair p i j) v)
  simp only [C,LinearMap.sum_apply,Module.End.mul_apply,map_sum]
  rfl

variable [FiniteDimensional ℂ V]

def traces : Traces d where
  T p := LinearMap.trace ℂ _ (A.onWeight D hd p)
  R p i j := LinearMap.trace ℂ _ (A.onWeight D hd p * A.pair p i j)
  comm p i j := by
    rw [← map_sub,← mul_sub,A.pair_comm,mul_smul_comm,mul_one,map_smul,smul_eq_mul]
  cyclic p i j := by
    let f := A.up p i j
    let g := (A.onWeight D hd p).comp (A.down p i j)
    have hc : f.comp g = A.onWeight D hd (move p i j 1) * A.pair (move p i j 1) i j := by
      apply LinearMap.ext
      intro v
      apply Subtype.ext
      exact LinearMap.congr_fun (hd i j).eq.symm (A.E j i (v : V))
    rw [← hc]
    exact LinearMap.trace_comp_comm' f g

theorem total_eq_trace (p : Exponent d) :
    total (A.traces D hd) p =
      LinearMap.trace ℂ _ (A.onWeight D hd p * A.onWeight A.C A.C_commute p) := by
  let L := A.onWeight D hd p
  have hdiag (i : Ix d) :
      LinearMap.trace ℂ _ (L * A.pair p i i) = (p i : ℂ)^2 * LinearMap.trace ℂ _ L := by
    rw [A.pair_diag,mul_smul_comm,mul_one,map_smul,smul_eq_mul]
  rw [A.cas_restrict]
  simp only [total,traces,mul_sum,map_sum,sum_mul,← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [← hdiag]
  let f := fun j => LinearMap.trace ℂ _ (L * A.pair p i j)
  have hsum : (∑ j, if i = j then f j else 0) = f i := by simp
  change f i + (∑ j, if i = j then 0 else f j) = ∑ j, f j
  rw [← hsum,← sum_add_distrib]
  exact sum_congr rfl fun j _ => by split <;> simp

end
end FixedRank.Radial.Action
