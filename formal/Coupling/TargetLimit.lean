import Coupling.Converge
import RareCells.TrueMarginal

/-! For fixed positive rare row labels the signed marginal converges to the
same finite Poisson factor for every calibrated alphabet with vanishing marked
radii. The remaining angles are fixed at zero throughout. -/
namespace FixedRank.RareCells
open Finset Extraction Concentration
noncomputable section
variable {n d g : ℕ}

theorem poisson_weight_error (j₀ : Fin n) (e : Fin n ↪ Fin (d+1))
    {z : ℝ} {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1)
    (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ)*geomMean z x w) = (ω j : ℝ))
    (hs : (∑ j, x (e j)) ≤ 1/4) :
    |monomialMarginal (g := g) e z x ω - poissonMargin ω| ≤
       42 * cost ω * (∑ j, (ω j : ℝ)) * (∑ j, x (e j)) := by
  let X := ∑ j, x (e j)
  let W := ∑ j, (ω j : ℝ)
  have hX : 0 ≤ X := sum_nonneg fun _ _ => (hx _).1
  have hW : 0 ≤ W := sum_nonneg fun _ _ => Nat.cast_nonneg _
  change X ≤ 1/4 at hs
  have h := calibrated_error j₀ (monomialLabels e) (geomMean z x) ω
    (h := 2*X) (D := 2*X*W) (geomMean_nonneg hz hz' hx) hω
    (by positivity) (by linarith only [hs])
    (fun _ hi => marked_mean_le e hz hz' hx (by change X ≤ 1/2; linarith only [hs])
      (unit_subset_marked _ hi)) (composite_calibrated e hz hz' hx ω hω)
  have hD : 2*X*W ≤ W := mul_le_of_le_one_left hW (by linarith only [hs])
  have hs' := mul_le_mul_of_nonneg_left hD (show 0 ≤ 16*X by positivity)
  have hC : 0 ≤ cost ω := sum_nonneg fun _ _ => abs_nonneg _
  apply h.trans
  calc
    cost ω * (8*(2*X)*(W+2*X*W)+5*(2*X*W)) ≤ cost ω*(42*W*X) :=
      mul_le_mul_of_nonneg_left (by linarith only [hs']) hC
    _ = _ := by change _ = 42*cost ω*W*X; ring

theorem real_weight_error_small (j₀ : Fin n) (ω : Fin n → ℕ) (hp : ∀ j, 0 < ω j)
    {ε : ℝ} (hε : 0 < ε) : ∃ δ : ℝ, 0 < δ ∧
      ∀ {d g : ℕ} (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ},
      0 < z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) → (∑ j, x (e j)) ≤ δ →
      (∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ)*geomMean z x w) = (ω j : ℝ)) →
      |trueMarginal (g := g) e z x ω - monomialMarginal (g := g) e z x ω| ≤ ε := by
  obtain ⟨η,hη,hw⟩ := weylRadius_close ω hp hε
  let W := ∑ j, (ω j : ℝ)
  have hW : 0 ≤ W := sum_nonneg fun _ _ => Nat.cast_nonneg _
  have hden : 0 < 3*(1+W) := by positivity
  let η' := min η (1/2 : ℝ)
  have hη' : 0 < η' := lt_min hη (by norm_num)
  refine ⟨η'/(3*(1+W)), div_pos hη' hden, ?_⟩
  intro d g e z x hz hz' hx hs hω
  let T := baseMass g z x (univ.map e)
  have habs (j) : |T * x (e j) - (ω j : ℝ)| ≤ η' := by
    have hsmall := (le_div_iff₀ hden).mp hs
    have hS : 0 ≤ ∑ j, x (e j) := sum_nonneg fun _ _ => (hx _).1
    exact (radius_approx e hz hz' hx ω hω j).trans (by change 3*(∑ j, x (e j))*W ≤ η'; linarith only [hsmall,hS])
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
  exact (actualSigned_sub_mixedSigned_le (univ : Finset (Letters d g)) (geomMean z x)
    (fun i θ => phase θ (monomialLabels e i)) ω (fun j => x (e j))
    (fun σ => atom_abs_re_le_one _ _ _ _ (fun i _ => geomMean_nonneg hz hz' hx i)
      (fun i _ => hphase (monomialLabels e i)))).trans hweight

theorem true_poisson_limit (j₀ : Fin n) (ω : Fin n → ℕ) (hp : ∀ j, 0 < ω j)
    {ε : ℝ} (hε : 0 < ε) : ∃ δ : ℝ, 0 < δ ∧
      ∀ {d g : ℕ} (e : Fin n ↪ Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ},
      0 < z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) → (∑ j, x (e j)) ≤ δ →
      (∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ)*geomMean z x w) = (ω j : ℝ)) →
      |trueMarginal (g := g) e z x ω - poissonMargin ω| ≤ ε := by
  obtain ⟨η,hη,hr⟩ := real_weight_error_small j₀ ω hp (half_pos hε)
  let C := 42 * cost ω * (∑ j, (ω j : ℝ))
  have hcost : 0 ≤ cost ω := sum_nonneg fun _ _ => abs_nonneg _
  have hC : 0 ≤ C := by dsimp [C]; positivity
  have hpos : 0 < C+1 := by positivity
  refine ⟨min (min η (1/4)) ((ε/2)/(C+1)), lt_min (lt_min hη (by norm_num))
    (div_pos (half_pos hε) hpos), ?_⟩
  intro d g e z x hz hz' hx hs hω
  have hη₁ := (hs.trans (min_le_left _ _)).trans (min_le_left _ _)
  have h₄ := (hs.trans (min_le_left _ _)).trans (min_le_right _ _)
  have hcr := (le_div_iff₀ hpos).mp (hs.trans (min_le_right _ _))
  have hX : 0 ≤ ∑ j, x (e j) := sum_nonneg fun _ _ => (hx _).1
  have ha := hr e hz hz' hx hη₁ hω
  have hb := poisson_weight_error j₀ e hz hz' hx ω hω h₄
  change _ ≤ C * (∑ j, x (e j)) at hb
  exact (abs_sub_le _ (monomialMarginal (g := g) e z x ω) _).trans (by linarith only [ha,hb,hcr,hX])

end
end FixedRank.RareCells
