import RankLayer.Project
import FreeLayer.Decompose
import FreeLayer.Dominance
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Removing a pure row reverses the outer inclusion on the kernel.
No dominance hypothesis is needed for the smaller weight. -/
namespace FixedRank.RankLayer
open Radial Radial.Words Module FreeLayer
noncomputable section
variable {a b d : ℕ} {p : Exponent d}

theorem pull_weight (f : HighGrid (a+1) b (grow b p)) (g : invariant a b d)
    (he : push g.val = f.val.val.val) : g ∈ (gridAction a b d).weight p := by
  rw [grid_weight_iff]
  intro w hw
  have hn : ¬ labelCondition (a+1) b (grow b p) (pack (insertZero w)) := by
    intro h
    apply hw
    refine ⟨(pack_spec w).1,(pack_spec w).2,fun i => ?_⟩
    have hh := h.2.2 i
    rw [pack_insertZero,Multiset.sum_cons,Pi.add_apply,Nat.cast_add,grow] at hh
    exact add_left_cancel hh
  have hz := (grid_weight_iff _ _).mp f.val.property _ hn
  rw [← he,push_formula _ g.property _ w (pack_insertZero w)] at hz
  have hp : 0 < (pack (insertZero w)).count (pureRow b d) := by
    rw [pack_insertZero]
    exact Multiset.count_pos.mpr (Multiset.mem_cons_self _ _)
  exact (mul_eq_zero.mp hz).resolve_left (Nat.cast_ne_zero.mpr hp.ne')

theorem view_kernel (a b : ℕ) (p : Exponent d) :
    LinearMap.ker (view (a+1) b (grow b p)) = LinearMap.range (highestPush a b p) := by
  ext f
  rw [LinearMap.mem_ker,view_iff,LinearMap.mem_range]
  constructor
  · intro h
    obtain ⟨g,hg,he⟩ := decompose _ f.val.val.property h
    have hw := pull_weight f ⟨g,hg⟩ he
    have hh : (⟨⟨g,hg⟩,hw⟩ : (gridAction a b d).weight p) ∈ (gridAction a b d).highest p := by
      intro i j hij
      apply gridPush_injective
      apply Subtype.ext
      change push (E i j g) = push 0
      rw [← push_raise _ _ hij,he,map_zero]
      exact congrArg Subtype.val (f.property i j hij)
    exact ⟨⟨_,hh⟩,Subtype.ext (Subtype.ext (Subtype.ext he))⟩
  · rintro ⟨g,rfl⟩ w hw
    change push g.val.val.val w = 0
    rw [push_apply]
    refine Finset.sum_eq_zero fun q _ => ite_eq_right (fun hq => hw ?_)
    rw [pack_delete q w,(pureAt_iff q w).mp hq]
    exact Multiset.mem_cons_self _ _

def dim (a b : ℕ) (p : Exponent d) := finrank ℂ (LinearMap.range (view a b p))

theorem split (a b : ℕ) (p : Exponent d) :
    finrank ℂ (HighGrid (a+1) b (grow b p)) =
      dim (a+1) b (grow b p) + finrank ℂ (HighGrid a b p) := by
  let _ : AddCommGroup ↥(HighGrid (a+1) b (grow b p)) := Module.addCommMonoidToAddCommGroup ℂ
  have h := LinearMap.finrank_range_add_finrank_ker (K:=ℂ)
    (V:=↥(HighGrid (a+1) b (grow b p))) (V₂:=GridFun (a+1) b d)
    (view (a+1) b (grow b p))
  rw [view_kernel,LinearMap.finrank_range_of_inj (highestPush_injective a b p)] at h
  exact h.symm

theorem full (a b : ℕ) (p : Exponent d) (i : Ix d) (hi : i ≠ 0) (hp : p 0 < p i + b) :
    dim (a+1) b p = finrank ℂ (HighGrid (a+1) b p) := by
  let q : Exponent d := fun i => p i - pureRow b d i
  have hq : grow b q = p := by funext i; simp [grow,q]
  have hz : ∀ f : HighGrid a b q, f = 0 := by
    intro f
    by_contra hn
    have hh := FreeLayer.dominant f hn (Fin.zero_le i)
    simp [q,pureRow_apply,hi] at hh
    omega
  have he : finrank ℂ (HighGrid a b q) = 0 := by
    let _ : Subsingleton ↥(HighGrid a b q) := ⟨fun x y => (hz x).trans (hz y).symm⟩
    exact finrank_zero_of_subsingleton
  have h := split a b q
  rw [hq,he,add_zero] at h
  exact h.symm

end
end FixedRank.RankLayer
