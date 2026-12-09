import Extraction.ApproxBlock
import Extraction.AverageBounds
import Extraction.PoissonFourier

/-! A sufficient smallness condition for positivity of an actual signed
block of independent geometric variables. Every cell increments exactly
one marked coordinate and the grouped means may approximate the specified integers.
The argument does not require the rest of the plethysm law to factor this way. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
variable {ι : Type*} {n : ℕ}

def shiftedIndex (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) (i : Fin n) : ℤ :=
  (ω i : ℤ) + ((σ i).val : ℤ) - (i.val : ℤ)

def blockAtom (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (k : Fin n → ℤ) : ℂ :=
  average n (fun θ => blockGeom S m J θ * shiftMode k θ)

theorem poisson_block_atom (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) :
    average n (fun θ => blockPoisson ω θ * shiftMode (shiftedIndex ω σ) θ) =
      (poissonShift ω σ : ℂ) := by
  have h (θ : Fin n → ℝ) : blockPoisson ω θ * shiftMode (shiftedIndex ω σ) θ =
      ∏ i, poissonWave (ω i) (shiftedIndex ω σ i) (θ i) := by
    unfold blockPoisson shiftMode
    rw [← prod_mul_distrib]
    rfl
  simp_rw [h]
  rw [average_prod_separated (fun i => poissonWave (ω i) (shiftedIndex ω σ i))
    (fun i => by unfold poissonWave; fun_prop)]
  unfold poissonShift
  rw [Complex.ofReal_prod]
  exact prod_congr rfl fun i _ => mean_poisson_entry ω i (σ i)

def blockError (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ) : ℝ :=
  8 * (∑ i ∈ S, (m i)^2) + 4 * ∑ j, |(∑ i ∈ S with J i = j, m i) - (ω j : ℝ)|

theorem block_atom_error (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2)
    (σ : Equiv.Perm (Fin n)) :
    ‖blockAtom S m J (shiftedIndex ω σ) - (poissonShift ω σ : ℂ)‖ ≤ blockError S m J ω := by
  rw [← poisson_block_atom]
  apply average_dist_le ((blockGeom_continuous S m J (fun i hi => (hm i hi).1)).mul
    (shiftMode_continuous _)) ((blockPoisson_continuous ω).mul (shiftMode_continuous _))
  exact approx_error_shifted S m J ω hm _

def rowWeight (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) : ℝ :=
  ((Equiv.Perm.sign σ : ℤ) : ℝ) * poissonRatio ω σ

def poissonMargin (ω : Fin n → ℕ) :=
  ∑ σ, rowWeight ω σ * poissonShift ω σ

def cost (ω : Fin n → ℕ) := ∑ σ, |rowWeight ω σ|

def signedBlock (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ) :=
  ∑ σ, rowWeight ω σ * (blockAtom S m J (shiftedIndex ω σ)).re

theorem signed_block_error (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n) (ω : Fin n → ℕ)
    (hm : ∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2) :
    |signedBlock S m J ω - poissonMargin ω| ≤ cost ω * blockError S m J ω := by
  unfold signedBlock poissonMargin cost
  rw [← sum_sub_distrib, sum_mul]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun σ _ => ?_
  rw [← mul_sub, abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  exact (Complex.abs_re_le_norm (blockAtom S m J (shiftedIndex ω σ) -
    (poissonShift ω σ : ℂ))).trans (block_atom_error S m J ω hm σ)

theorem positive_rare_block (ω : Fin n → ℕ) (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ (S : Finset ι) (m : ι → ℝ) (J : ι → Fin n),
      (∀ i ∈ S, 0 ≤ m i ∧ m i ≤ 1/2) →
      blockError S m J ω ≤ ε → poissonMargin ω / 2 ≤ signedBlock S m J ω := by
  have hp' : 0 < poissonMargin ω := poisson_signed_pos ω hmono hp
  have hc : 0 ≤ cost ω := sum_nonneg fun σ _ => abs_nonneg _
  have hd : 0 < 2 * (1 + cost ω) := by positivity
  refine ⟨poissonMargin ω / (2 * (1+cost ω)), div_pos hp' hd, ?_⟩
  intro S m J hm he
  have h := signed_block_error S m J ω hm
  have he' := (le_div_iff₀ hd).mp he
  have hnn : 0 ≤ blockError S m J ω := by
    unfold blockError
    positivity
  linarith only [neg_le_abs (signedBlock S m J ω - poissonMargin ω), h, he', hnn]

end
end FixedRank.Extraction
