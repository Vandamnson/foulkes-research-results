import Conditioned.Reindex
import Conditioned.Integral

/-! Exact antisymmetrization for any nonempty finite set of permutations
preserving the radii. The signed phase depends on the row angles alone.
After extracting the count, only a finite sum of modes remains. -/
namespace FixedRank.Conditioned
open Finset Extraction Coupling
noncomputable section
variable {d a g r : ℕ}

def correction (S : Finset (Equiv.Perm (Fin r))) (l : Fin r → ℕ) (φ : Fin r → ℝ) : ℂ :=
  (S.card : ℂ)⁻¹ * ∑ π ∈ S, ((Equiv.Perm.sign π : ℤ) : ℂ) * shiftMode (shift l π) φ

theorem continuous_anchor : Continuous (fun θ : Fin r → ℝ => (Fin.cons 0 θ : Fin (r+1) → ℝ)) := by
  refine continuous_pi fun i => ?_
  refine Fin.cases ?_ (fun j => ?_) i
  · simp only [Fin.cons_zero]
    exact continuous_const
  · simp only [Fin.cons_succ]
    exact continuous_apply j

theorem signed_continuous (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ)
    (hx : ∀ i, 0 < x i) : Continuous (signedFunction a g l x) := by
  have he : signedFunction a g l x = fun θ => expandedIntegrand a g l x (Fin.cons 0 θ) :=
    funext fun θ => (expanded_factor a g l x (Fin.cons 0 θ) hx).symm
  rw [he]
  have hc : Continuous (expandedIntegrand a g l x) := by
    unfold expandedIntegrand
    refine continuous_finsetSum _ fun j _ => continuous_const.mul ?_
    unfold mode
    fun_prop
  exact hc.comp continuous_anchor

theorem signed_correction {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i)
    (S : Finset (Equiv.Perm (Fin (d+2)))) (hne : S.Nonempty)
    (hs : ∀ π ∈ S, ∀ i, x (π i) = x i) :
    average (d+1) (fun θ => signedFunction a g l x θ * correction S l (Fin.cons 0 θ)) =
      average (d+1) (signedFunction a g l x) := by
  let F (π : Equiv.Perm (Fin (d+2))) (θ : Fin (d+1) → ℝ) :=
    ((Equiv.Perm.sign π : ℤ) : ℂ) *
      (signedFunction a g l x θ * shiftMode (shift l π) (Fin.cons 0 θ))
  have hc (π) : Continuous (F π) := continuous_const.mul
    ((signed_continuous a g l x hx).mul ((shiftMode_continuous (shift l π)).comp continuous_anchor))
  have he (θ : Fin (d+1) → ℝ) :
      signedFunction a g l x θ * correction S l (Fin.cons 0 θ) =
        (S.card : ℂ)⁻¹ * ∑ π ∈ S, F π θ := by
    rw [correction, mul_left_comm, mul_sum]
    exact congrArg ((S.card : ℂ)⁻¹ * ·) (sum_congr rfl fun π _ => mul_left_comm _ _ _)
  have hv (π) (hπ : π ∈ S) : average (d+1) (F π) = average (d+1) (signedFunction a g l x) := by
    unfold F
    rw [average_const_mul, shifted_signed hl x hx π (hs π hπ), ← mul_assoc]
    rcases Int.units_eq_one_or (Equiv.Perm.sign π) with h | h <;> simp [h]
  have hn : (S.card : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (card_pos.mpr hne).ne'
  rw [funext he, average_const_mul, average_finsetSum S F hc, sum_congr rfl hv, sum_const,
    nsmul_eq_mul, inv_mul_cancel_left₀ hn]

theorem joint_correction {l : Shape (d+1)} (hl : IsShape a g l) {z : ℝ} {x : Fin (d+2) → ℝ}
    (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (S : Finset (Equiv.Perm (Fin (d+2)))) (hne : S.Nonempty)
    (hs : ∀ π ∈ S, ∀ i, x (π i) = x i) :
    average (d+2) (fun ψ => integrand a g l z x ψ * correction S l (Fin.cons 0 (Fin.tail ψ))) =
      integral a g l z x := by
  have hm (F : ℝ → ℂ) (A : ℂ) : mean (fun t => F t * A) = mean F * A := by
    unfold mean
    rw [intervalIntegral.integral_mul_const, div_mul_eq_mul_div]
  unfold integral
  conv_lhs => rw [average]
  conv_rhs => rw [average]
  simp only [Fin.tail_cons]
  simp_rw [hm, integrate_count a g l hz hz' hx, mul_assoc]
  rw [average_const_mul, signed_correction hl x (fun i => (hx i).1) S hne hs, average_const_mul]

end
end FixedRank.Conditioned
