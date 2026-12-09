import RareCells.Reweight
import RareCells.RateApprox
import RareCells.LongLine

/-! The signed rare-row marginal for the actual radii of the degree-g monomial
alphabet. The count and all other Fourier angles are set to zero. -/
namespace FixedRank.RareCells
open Finset Extraction Concentration
noncomputable section
variable {n : ℕ}

theorem atom_abs_re_le_one {ι : Type*} (S : Finset ι) (m : ι → ℝ)
    (f : ι → (Fin n → ℝ) → ℂ) (k : Fin n → ℤ) (hm : ∀ i ∈ S, 0 ≤ m i)
    (hf : ∀ i ∈ S, ∀ θ, ‖f i θ‖ ≤ 1) : |(mixedAtom S m f k).re| ≤ 1 := by
  refine (Complex.abs_re_le_norm _).trans (average_norm_le _ fun θ => ?_)
  rw [norm_mul, shiftMode_norm, mul_one, mixedGeom, norm_prod]
  exact prod_le_one₀ (fun _ _ => norm_nonneg _) fun i hi =>
    rarePhi_norm_le_one (hm i hi) (hf i hi θ)

def trueMarginal {d g : ℕ} (e : Fin n ↪ Fin (d+1)) (z : ℝ) (x : Fin (d+1) → ℝ)
    (ω : Fin n → ℕ) : ℝ := actualSigned (univ : Finset (Letters d g))
      (geomMean z x) (fun i θ => phase θ (monomialLabels e i)) ω (fun j => x (e j))

theorem true_marginal_small (j₀ : Fin n) (ω : Fin n → ℕ) (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ {d g : ℕ} (e : Fin n ↪ Fin (d+1))
      {z : ℝ} {x : Fin (d+1) → ℝ}, 0 < z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) →
      (∑ j, x (e j)) ≤ ε →
      (∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ) * geomMean z x w) = (ω j : ℝ)) →
      poissonMargin ω / 8 ≤ trueMarginal (g := g) e z x ω := by
  obtain ⟨ε₁,h₁,hmarg⟩ := monomial_marginal_small j₀ ω hmono hp
  have hpM : 0 < poissonMargin ω := poisson_signed_pos ω hmono hp
  obtain ⟨η,hη,hw⟩ := weylRadius_close ω hp (show 0 < poissonMargin ω / 8 by positivity)
  let W := ∑ j, (ω j : ℝ)
  have hW : 0 ≤ W := sum_nonneg fun _ _ => Nat.cast_nonneg _
  have hden : 0 < 3*(1+W) := by positivity
  let η' := min η (1/2 : ℝ)
  have hη' : 0 < η' := lt_min hη (by norm_num)
  refine ⟨min ε₁ (η'/(3*(1+W))), lt_min h₁ (div_pos hη' hden), ?_⟩
  intro d g e z x hz hz' hx hs hω
  have hm := hmarg e hz hz' hx (hs.trans (min_le_left _ _)) hω
  let T := baseMass g z x (univ.map e)
  have habs (j) : |T * x (e j) - (ω j : ℝ)| ≤ η' := by
    have h := radius_approx e hz hz' hx ω hω j
    have hsmall := (le_div_iff₀ hden).mp (hs.trans (min_le_right _ _))
    have hS : 0 ≤ ∑ j, x (e j) := sum_nonneg fun _ _ => (hx _).1
    exact le_trans h (by change 3 * (∑ j, x (e j)) * W ≤ η'; linarith only [hsmall,hS])
  have hT : T ≠ 0 := by
    intro ht
    have ha := habs j₀
    rw [ht, zero_mul, zero_sub, abs_neg, abs_of_nonneg (Nat.cast_nonneg _)] at ha
    have hn : (1:ℝ) ≤ (ω j₀:ℝ) := by exact_mod_cast hp j₀
    linarith only [ha, hn, show η' ≤ 1/2 from min_le_right _ _]
  have hweight := hw (fun j => T*x (e j)) (fun j => (habs j).trans (min_le_left _ _))
  change (∑ σ, |weylRadius (fun j => T*(fun t => x (e t)) j) σ - rowWeight ω σ|) ≤ _ at hweight
  simp_rw [weylRadius_smul _ T hT] at hweight
  have hphase (b : Fin n → ℕ) (θ : Fin n → ℝ) : ‖phase θ b‖ ≤ 1 := by
    simp only [phase, norm_prod, norm_pow, Complex.norm_exp_I_mul_ofReal, one_pow, prod_const_one, le_refl]
  have herr := (actualSigned_sub_mixedSigned_le (univ : Finset (Letters d g)) (geomMean z x)
    (fun i θ => phase θ (monomialLabels e i)) ω (fun j => x (e j))
    (fun σ => atom_abs_re_le_one _ _ _ _ (fun i _ => geomMean_nonneg hz hz' hx i)
      (fun i _ => hphase (monomialLabels e i)))).trans hweight
  change |trueMarginal (g := g) e z x ω - monomialMarginal (g := g) e z x ω| ≤ _ at herr
  linarith only [neg_le_abs (trueMarginal (g := g) e z x ω - monomialMarginal (g := g) e z x ω), herr, hm]

theorem true_marginal_long (j₀ : Fin n) (ω : Fin n → ℕ)
    (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) {v z₀ : ℝ} (hv : 0 < v) (hz₀ : 0 < z₀) :
    ∃ N : ℕ, ∀ {a g d : ℕ}, N ≤ a → a ≤ g →
      ∀ (e : Fin n ↪ Fin (d+1)) (k : Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ},
      z₀ ≤ z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) →
      0 < x k → v ≤ x k ^ a →
      (∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ) * geomMean z x w) = (ω j : ℝ)) →
      poissonMargin ω / 8 ≤ trueMarginal (g := g) e z x ω := by
  obtain ⟨ε,hε,he⟩ := true_marginal_small j₀ ω hmono hp
  obtain ⟨N,hN⟩ := long_line_small ω hv hz₀ hε
  refine ⟨N, ?_⟩
  intro a g d hNa hag e k z x hzz hz' hx hk hpow hω
  exact he e (hz₀.trans_le hzz) hz' hx (hN hNa hag e k hzz hz' hx hk hpow hω) hω

end
end FixedRank.RareCells
