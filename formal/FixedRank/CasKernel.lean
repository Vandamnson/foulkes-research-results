import FixedRank.CasAction
import FixedRank.CasForm
import FixedRank.Central

/-! At a dominant label the lowest possible Casimir eigenspace consists
exactly of highest vectors. It is absent on all other Weyl shifts. -/
namespace FixedRank.Radial.Action
open Finset
noncomputable section
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]
variable (A : Action d V)

def shiftC (n : ℤ) := A.C - (n : ℂ) • (1 : Module.End ℂ V)

theorem shiftC_commute (n : ℤ) (i j : Ix d) : Commute (A.shiftC n) (A.E i j) := by
  change (A.C - _) * _ = _ * (A.C - _)
  rw [sub_mul,mul_sub,(A.C_commute i j).eq,smul_mul_assoc,mul_smul_comm,one_mul,mul_one]

def shiftOn (p : Exponent d) (n : ℤ) :=
  A.onWeight (A.shiftC n) (A.shiftC_commute n) p

theorem shiftOn_apply (p : Exponent d) (n : ℤ) (v : A.weight p) :
    (A.shiftOn p n v : V) = A.C (v : V) - (n : ℂ) • (v : V) := rfl

def energy (P : A.PositiveForm) (v : V) : ℝ :=
  ∑ i : Ix d, ∑ j : Ix d, if i < j then P.B (A.E i j v) (A.E i j v) else 0

theorem energy_nonneg (P : A.PositiveForm) (v : V) : 0 ≤ A.energy P v := by
  exact sum_nonneg fun i _ => sum_nonneg fun j _ => by split <;> [exact P.nonneg _; exact le_rfl]

theorem energy_eq (P : A.PositiveForm) (p : Exponent d) (v : A.weight p) (n : ℤ) :
    P.B v (A.shiftOn p n v) =
      ((casInt p : ℝ) - n) * P.B v v + 2 * A.energy P v := by
  rw [A.shiftOn_apply,A.C_apply,P.sub_right,P.add,P.scale,P.scale,
    show (2 : ℂ) = ((2 : ℤ) : ℂ) by norm_num,P.scale]
  have he : P.B v (∑ i : Ix d, ∑ j : Ix d,
      if i < j then A.E j i (A.E i j (v : V)) else 0) = A.energy P v := by
    simp only [P.sum_right,energy]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    split
    · rw [P.adjoint]
    · rw [P.zero_right]
  rw [he]
  push_cast
  ring

theorem kernel_low (P : A.PositiveForm) (p : Exponent d) (n : ℤ) (hn : n < casInt p) :
    LinearMap.ker (A.shiftOn p n) = ⊥ := by
  apply eq_bot_iff.mpr
  intro v hv
  rw [Submodule.mem_bot]
  by_contra hne
  have hv' : (v : V) ≠ 0 := fun h => hne (Subtype.ext h)
  have hh := A.energy_eq P p v n
  rw [LinearMap.mem_ker.mp hv,Submodule.coe_zero,P.zero_right] at hh
  have hpos := mul_pos (sub_pos.mpr (show (n : ℝ) < casInt p by exact_mod_cast hn))
    (P.positive _ hv')
  linarith only [hh,hpos,A.energy_nonneg P v]

theorem kernel_highest (P : A.PositiveForm) (p : Exponent d) :
    LinearMap.ker (A.shiftOn p (casInt p)) = A.highest p := by
  ext v
  rw [LinearMap.mem_ker,A.mem_highest]
  constructor
  · intro hv i j hij
    have hh := A.energy_eq P p v (casInt p)
    rw [hv,Submodule.coe_zero,P.zero_right,sub_self,zero_mul,zero_add] at hh
    have hz : A.energy P v = 0 := by linarith
    have hrow (a b : Ix d) : 0 ≤
        if a < b then P.B (A.E a b v) (A.E a b v) else 0 := by
      split <;> [exact P.nonneg _; exact le_rfl]
    have h1 := (sum_eq_zero_iff_of_nonneg (fun a _ => sum_nonneg fun b _ =>
      hrow a b)).mp hz i (mem_univ _)
    have h2 := (sum_eq_zero_iff_of_nonneg (fun b _ => hrow i b)).mp h1 j (mem_univ _)
    rw [ite_eq_left hij] at h2
    exact Classical.byContradiction fun h => (P.positive _ h).ne' h2
  · intro hv
    apply Subtype.ext
    rw [A.shiftOn_apply,A.C_apply]
    have he : (∑ i : Ix d, ∑ j : Ix d,
        if i < j then A.E j i (A.E i j (v : V)) else 0) = 0 := by
      refine sum_eq_zero fun i _ => sum_eq_zero fun j _ => ?_
      split
      next h => rw [hv i j h,map_zero]
      next => rfl
    rw [he,smul_zero,add_zero,sub_self,Submodule.coe_zero]

end
end FixedRank.Radial.Action
