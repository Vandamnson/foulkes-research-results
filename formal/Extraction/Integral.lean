import Extraction.Alternating
import Extraction.Torus

/-! The full Weyl alternation is a finite Fourier sum. Averaging over
all coordinates selects exactly the shifted weight fibers of the
alternant and gives the ordinary Schur coefficient times its monomial. -/
namespace FixedRank.Extraction
open Finset
open Concentration (Letters)
noncomputable section
variable {d a g : ℕ}

def modeIndex (σ : Equiv.Perm (Fin (d+2))) (s : Sym (Letters d g) a) (i : Fin (d+2)) : ℤ :=
  (fullSum s i : ℤ) + (i.val : ℤ) - ((σ i).val : ℤ)

def targetIndex (l : Shape (d+1)) (i : Fin (d+2)) : ℤ := (l i : ℤ)

theorem modeIndex_eq_iff (l : Shape (d+1)) (σ : Equiv.Perm (Fin (d+2)))
    (s : Sym (Letters d g) a) : modeIndex σ s = targetIndex l ↔ hit l σ s := by
  constructor
  · intro h i
    have he := congrFun h i
    change (fullSum s i : ℤ) + (i.val : ℤ) - ((σ i).val : ℤ) = (l i : ℤ) at he
    change fullSum s i + i.val = l i + (σ i).val
    omega
  · intro h
    funext i
    have he := h i
    change (fullSum s i : ℤ) + (i.val : ℤ) - ((σ i).val : ℤ) = (l i : ℤ)
    omega

def expandedIntegrand (a g : ℕ) (l : Shape (d+1)) (x θ : Fin (d+2) → ℝ) : ℂ :=
  ∑ j : Equiv.Perm (Fin (d+2)) × Sym (Letters d g) a,
    (((Equiv.Perm.sign j.1 : ℤ) : ℂ) * (ratio x j.1 : ℂ) *
      (Concentration.mass (basisWeight x) j.2.val : ℂ)) *
      mode (modeIndex j.1 j.2) (targetIndex l) θ

theorem average_expanded {l : Shape (d+1)} (hl : IsShape a g l)
    (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) :
    average (d+2) (expandedIntegrand a g l x) = (mon x l : ℂ) * (coeff a g l : ℂ) := by
  have hw := congrArg (fun z : ℝ => (z : ℂ)) (signed_sum hl x hx)
  simp only [Complex.ofReal_sum, Complex.ofReal_mul, Complex.ofReal_intCast] at hw
  refine Eq.trans ?_ hw
  unfold expandedIntegrand
  rw [average_extract, sum_filter, Fintype.sum_prod_type]
  refine sum_congr rfl fun σ _ => ?_
  rw [mul_sum, sum_filter]
  refine sum_congr rfl fun s _ => ?_
  simp only [modeIndex_eq_iff]

end
end FixedRank.Extraction
