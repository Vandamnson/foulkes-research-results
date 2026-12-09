import FixedRank.ActionTraces
import FixedRank.RadialTrace
import FixedRank.SplitInverse
import FixedRank.TraceRank
import FixedRank.CasKernel

/-! Highest-weight extraction by a partial inverse of the shifted
Casimir. The proof uses only the matrix-unit brackets and a positive
contravariant pairing. In particular it does not invoke a classification
of irreducibles or require a direct-sum decomposition into weight spaces. -/
namespace FixedRank.Radial.Action
open Finset
noncomputable section
variable {d : ℕ} {V : Type*} [AddCommGroup V] [Module ℂ V]
  [FiniteDimensional ℂ V]
variable (A : Action d V)

theorem projection_trace (n : ℤ) (D : Module.End ℂ V)
    (hd : ∀ i j, Commute D (A.E i j)) (hi : A.shiftC n * D * A.shiftC n = A.shiftC n)
    (p : Exponent d) :
    total (A.traces D hd) p - (n : ℂ) * (A.traces D hd).T p =
      (Module.finrank ℂ (A.weight p) : ℂ) -
        (Module.finrank ℂ (LinearMap.ker (A.shiftOn p n)) : ℂ) := by
  have hin : A.shiftOn p n * A.onWeight D hd p * A.shiftOn p n = A.shiftOn p n := by
    apply LinearMap.ext
    intro v
    exact Subtype.ext (LinearMap.congr_fun hi v)
  have eq : A.shiftOn p n = A.onWeight A.C A.C_commute p -
      (n : ℂ) • (1 : Module.End ℂ (A.weight p)) := by
    apply LinearMap.ext
    intro v
    exact Subtype.ext rfl
  rw [← trace_partial_inverse _ _ hin,A.total_eq_trace,eq,mul_sub,mul_smul_comm,
    mul_one,map_sub,map_smul,smul_eq_mul]
  rfl

theorem signed_kernel (P : A.PositiveForm) (x : Exponent d) :
    (∑ σ : Perm d, sign σ * ((Module.finrank ℂ (A.weight (point x σ)) : ℂ) -
      (Module.finrank ℂ (LinearMap.ker
        (A.shiftOn (point x σ) (casInt (point x 1)))) : ℂ))) = 0 := by
  let n := casInt (point x 1)
  obtain ⟨D,hcomm,hi,_⟩ := split_inverse (A.shiftC n) (A.shift_disjoint P n)
  have hd := fun i j => hcomm (A.E i j) (A.shiftC_commute n i j)
  have h := radial_trace (A.traces D hd) x
  rw [← cas_cast] at h
  refine Eq.trans ?_ h
  exact sum_congr rfl fun σ _ => congrArg (sign σ * ·)
    (A.projection_trace n D hd hi (point x σ)).symm

theorem highest_dimension (P : A.PositiveForm) (x : Exponent d) (hx : StrictAnti x) :
    (∑ σ : Perm d, sign σ * (Module.finrank ℂ (A.weight (point x σ)) : ℂ)) =
      (Module.finrank ℂ (A.highest (point x 1)) : ℂ) := by
  have h := A.signed_kernel P x
  simp only [mul_sub,sum_sub_distrib] at h
  rw [sub_eq_zero.mp h]
  rw [sum_eq_single 1]
  · rw [A.kernel_highest P]
    simp [sign]
  · intro σ _ hσ
    rw [A.kernel_low P _ _ (cas_gap x hx σ hσ)]
    simp
  · simp

/-- The integer version in precisely the convention of 'cleared'. -/
theorem weyl_dimension (P : A.PositiveForm) (l : Shape d) (hl : Antitone l) :
    (∑ σ : Perm d, (Equiv.Perm.sign σ : ℤ) *
      (Module.finrank ℂ (A.weight (fun i => shifted l i + (σ i).val)) : ℤ)) =
      (Module.finrank ℂ (A.highest (fun i => l i)) : ℤ) := by
  have h := A.highest_dimension P (shifted l) (shifted_strict hl)
  have e : point (shifted l) 1 = fun i => (l i : ℤ) := by
    funext i
    simp [point,shifted]
  rw [e] at h
  apply Int.cast_injective (α := ℂ)
  push_cast
  exact h

end
end FixedRank.Radial.Action
