import Extraction.Perturb
import Extraction.Sparse

/-! Signed Fourier extraction with additional cells and changes in the phases of
the retained cells. The allowable error is uniform in the angles being averaged.
Other parameters in the phases may be held fixed. -/
namespace FixedRank.Extraction
open Finset
noncomputable section
universe u
variable {ι : Type u} {n : ℕ}

def mixedGeom (S : Finset ι) (m : ι → ℝ) (z : ι → (Fin n → ℝ) → ℂ)
    (θ : Fin n → ℝ) : ℂ := ∏ i ∈ S, rarePhi (m i) (z i θ)

def mixedAtom (S : Finset ι) (m : ι → ℝ) (z : ι → (Fin n → ℝ) → ℂ)
    (k : Fin n → ℤ) : ℂ := average n (fun θ => mixedGeom S m z θ * shiftMode k θ)

def mixedSigned (S : Finset ι) (m : ι → ℝ) (z : ι → (Fin n → ℝ) → ℂ)
    (ω : Fin n → ℕ) : ℝ := ∑ σ, rowWeight ω σ * (mixedAtom S m z (shiftedIndex ω σ)).re

/-- Maximum error need only be estimated angle by angle before the integration. -/
def phaseError [DecidableEq ι] (S G : Finset ι) (m : ι → ℝ) (J : ι → Fin n)
    (z : ι → (Fin n → ℝ) → ℂ) (θ : Fin n → ℝ) : ℝ :=
  (∑ i ∈ G, m i * ‖z i θ - Complex.exp (Complex.I * (θ (J i) : ℂ))‖) +
    2 * ∑ i ∈ S \ G, m i

theorem mixedGeom_continuous (S : Finset ι) (m : ι → ℝ)
    (z : ι → (Fin n → ℝ) → ℂ) (hm : ∀ i ∈ S, 0 ≤ m i)
    (hz : ∀ i ∈ S, Continuous (z i)) (hd : ∀ i ∈ S, ∀ θ, ‖z i θ‖ ≤ 1) :
    Continuous (mixedGeom S m z) := by
  unfold mixedGeom
  refine continuous_finsetProd S fun i hi => ?_
  unfold rarePhi
  apply Continuous.div continuous_const
  · unfold rareU
    exact continuous_const.sub (continuous_const.mul ((hz i hi).sub continuous_const))
  · intro θ h
    have hr := rareU_re (hm i hi) (hd i hi θ)
    rw [← sub_eq_zero.mp h, Complex.one_re] at hr
    norm_num at hr

theorem mixed_atom_error [DecidableEq ι] (S G : Finset ι) (hG : G ⊆ S)
    (m : ι → ℝ) (J : ι → Fin n) (z : ι → (Fin n → ℝ) → ℂ) (k : Fin n → ℤ)
    (hm : ∀ i ∈ S, 0 ≤ m i) (hz : ∀ i ∈ S, Continuous (z i))
    (hd : ∀ i ∈ S, ∀ θ, ‖z i θ‖ ≤ 1) {E : ℝ}
    (hE : ∀ θ, phaseError S G m J z θ ≤ E) :
    ‖mixedAtom S m z k - blockAtom G m J k‖ ≤ E := by
  apply average_dist_le ((mixedGeom_continuous S m z hm hz hd).mul (shiftMode_continuous k))
    ((blockGeom_continuous G m J (fun i hi => hm i (hG hi))).mul (shiftMode_continuous k))
  intro θ
  change ‖mixedGeom S m z θ * shiftMode k θ - blockGeom G m J θ * shiftMode k θ‖ ≤ E
  rw [← sub_mul, norm_mul, shiftMode_norm, mul_one]
  exact (mixed_phase_error S G hG m (fun i => z i θ)
    (fun i => Complex.exp (Complex.I * (θ (J i) : ℂ)))
    hm (fun i hi => hd i hi θ) (fun i _ => (Complex.norm_exp_I_mul_ofReal _).le)).trans (hE θ)

theorem mixed_signed_error [DecidableEq ι] (S G : Finset ι) (hG : G ⊆ S)
    (m : ι → ℝ) (J : ι → Fin n) (z : ι → (Fin n → ℝ) → ℂ) (ω : Fin n → ℕ)
    (hm : ∀ i ∈ S, 0 ≤ m i) (hz : ∀ i ∈ S, Continuous (z i))
    (hd : ∀ i ∈ S, ∀ θ, ‖z i θ‖ ≤ 1) {E : ℝ}
    (hE : ∀ θ, phaseError S G m J z θ ≤ E) :
    |mixedSigned S m z ω - signedBlock G m J ω| ≤ cost ω * E := by
  unfold mixedSigned signedBlock cost
  rw [← sum_sub_distrib, sum_mul]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun σ _ => ?_
  rw [← mul_sub, abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  exact (Complex.abs_re_le_norm
    (mixedAtom S m z (shiftedIndex ω σ) - blockAtom G m J (shiftedIndex ω σ))).trans
    (mixed_atom_error S G hG m J z _ hm hz hd hE)

/-- A sparse retained block still has at least a quarter of the Poisson margin,
uniformly over the cell index type, provided the additional cells and phase
changes consume at most a quarter of that margin. -/
theorem positive_mixed_sparse (ω : Fin n → ℕ) (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) :
    ∃ δ : ℝ, 0 < δ ∧ δ ≤ 1/2 ∧
      ∀ {ι : Type u} [DecidableEq ι] (S G : Finset ι), G ⊆ S →
      ∀ (m : ι → ℝ) (J : ι → Fin n) (z : ι → (Fin n → ℝ) → ℂ) (E : ℝ),
      (∀ i ∈ S, 0 ≤ m i) → (∀ i ∈ G, m i ≤ δ) → rateDiscrepancy G m J ω ≤ δ →
      (∀ i ∈ S, Continuous (z i)) → (∀ i ∈ S, ∀ θ, ‖z i θ‖ ≤ 1) →
      (∀ θ, phaseError S G m J z θ ≤ E) → cost ω * E ≤ poissonMargin ω / 4 →
      poissonMargin ω / 4 ≤ mixedSigned S m z ω := by
  obtain ⟨δ, hδ, hδ2, hs⟩ := positive_sparse_block.{u} ω hmono hp
  refine ⟨δ, hδ, hδ2, ?_⟩
  intro ι _ S G hG m J z E hm hmax herr hz hd hE hcost
  have hpos := hs G m J (fun i hi => ⟨hm i (hG hi), hmax i hi⟩) herr
  have hpert := mixed_signed_error S G hG m J z ω hm hz hd hE
  linarith only [neg_le_abs (mixedSigned S m z ω - signedBlock G m J ω), hpert, hpos, hcost]

end
end FixedRank.Extraction
