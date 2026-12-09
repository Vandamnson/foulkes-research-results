import Conditioned.Relabel
import Conditioned.SignRatio
import Conditioned.Shift
import Extraction.Signed

/-! Reindexing the Fourier coefficients, including permutations moving
the anchored row. The count is already fixed, so the omitted frequency
is determined by the homogeneous degree. -/
namespace FixedRank.Conditioned
open Finset Extraction
open Concentration (Letters)
noncomputable section
variable {d a g : ℕ}

abbrev Terms (d a g : ℕ) := Equiv.Perm (Fin (d+2)) × Sym (Letters d g) a

def amplitude (x : Fin (d+2) → ℝ) (j : Terms d a g) : ℂ :=
  ((Equiv.Perm.sign j.1 : ℤ) : ℂ) * (ratio x j.1 : ℂ) *
    (Concentration.mass (basisWeight x) j.2.val : ℂ)

def frequency (j : Terms d a g) := modeIndex j.1 j.2

theorem hit_relabel (l : Shape (d+1)) (π σ : Equiv.Perm (Fin (d+2)))
    (s : Sym (Letters d g) a) :
    modeIndex (σ * π) (relabel π s) = permutedTarget l π ↔ modeIndex σ s = targetIndex l := by
  rw [modeIndex_eq_permutedTarget_iff]
  simp only [fullSum_relabel, Equiv.Perm.mul_apply]
  constructor
  · intro h
    funext i
    obtain ⟨j,rfl⟩ := π.surjective i
    have hj := h j
    unfold modeIndex targetIndex
    omega
  · intro h i
    have hi := congrFun h (π i)
    unfold modeIndex targetIndex at hi
    omega

theorem filter_shift (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ)
    (π : Equiv.Perm (Fin (d+2))) (hπ : ∀ i, x (π i) = x i) :
    (∑ j : Terms d a g with frequency j = permutedTarget l π, amplitude x j) =
      ((Equiv.Perm.sign π : ℤ) : ℂ) *
        ∑ j : Terms d a g with frequency j = targetIndex l, amplitude x j := by
  let E : Terms d a g ≃ Terms d a g := (Equiv.mulRight π).prodCongr (relabel π)
  rw [sum_filter, sum_filter, ← Equiv.sum_comp E, mul_sum]
  refine sum_congr rfl fun j _ => ?_
  change (if modeIndex (j.1 * π) (relabel π j.2) = permutedTarget l π then
    amplitude x (j.1 * π, relabel π j.2) else 0) = _
  simp only [hit_relabel, mul_ite, mul_zero]
  simp only [amplitude, frequency, sign_ratio_stabilizer x π j.1 hπ,
    mass_relabel π j.2 x hπ, mul_assoc]

theorem shifted_signed {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i)
    (π : Equiv.Perm (Fin (d+2))) (hπ : ∀ i, x (π i) = x i) :
    average (d+1) (fun θ => signedFunction a g l x θ * shiftMode (shift l π) (Fin.cons 0 θ)) =
      ((Equiv.Perm.sign π : ℤ) : ℂ) * average (d+1) (signedFunction a g l x) := by
  let F (k : Fin (d+2) → ℤ) (θ : Fin (d+1) → ℝ) :=
    ∑ j : Terms d a g, amplitude x j * mode (frequency j) k (Fin.cons 0 θ)
  have he (θ : Fin (d+1) → ℝ) : signedFunction a g l x θ = F (targetIndex l) θ :=
    (expanded_factor a g l x (Fin.cons 0 θ) hx).symm
  have hshift (θ : Fin (d+1) → ℝ) :
      signedFunction a g l x θ * shiftMode (shift l π) (Fin.cons 0 θ) =
        F (permutedTarget l π) θ := by
    rw [he]
    unfold F
    rw [sum_mul]
    refine sum_congr rfl fun j _ => ?_
    rw [mul_assoc]
    exact congrArg (amplitude x j * ·) (mode_mul_shiftMode (frequency j) l π (Fin.cons 0 θ))
  have hav (k : Fin (d+2) → ℤ) (hk : (∑ i, k i) = ∑ i, targetIndex l i) :
      average (d+1) (F k) = ∑ j : Terms d a g with frequency j = k, amplitude x j := by
    unfold F
    rw [anchored_average _ _ _ _ (fun j _ => (index_total hl j.1 j.2).trans hk.symm),
      average_extract]
  rw [funext hshift, funext he, hav _ (sum_permutedTarget l π), hav _ rfl, filter_shift a g l x π hπ]

end
end FixedRank.Conditioned
