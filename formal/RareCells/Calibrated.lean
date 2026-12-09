import RareCells.Geometry
import RareCells.Marginal

/-! Rare-coordinate marginal of the geometric product over all degree-g monomials.
The other Fourier angles are zero. Permutation weights here are the Poisson-mean
ratios. The full Schur integral also involves the remaining angles and radii. -/
namespace FixedRank.RareCells
open Finset Concentration Extraction
noncomputable section
variable {n : ℕ}

def monomialMarginal {d g : ℕ} (e : Fin n ↪ Fin (d+1)) (z : ℝ)
    (x : Fin (d+1) → ℝ) (ω : Fin n → ℕ) : ℝ :=
  mixedSigned (univ : Finset (Letters d g)) (geomMean z x)
    (fun i θ => phase θ (monomialLabels e i)) ω

theorem monomial_marginal_small (j₀ : Fin n) (ω : Fin n → ℕ)
    (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ {d g : ℕ} (e : Fin n ↪ Fin (d+1))
      {z : ℝ} {x : Fin (d+1) → ℝ}, 0 < z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) →
      (∑ j, x (e j)) ≤ ε →
      (∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ)) →
      poissonMargin ω / 4 ≤ monomialMarginal (g := g) e z x ω := by
  obtain ⟨δ, hd, hd2, h⟩ := positive_calibrated_marginal.{0} j₀ ω hmono hp
  let W := ∑ j, (ω j : ℝ)
  have hW : 0 ≤ W := sum_nonneg fun j _ => Nat.cast_nonneg _
  have hden : 0 < 2*(1+W) := by positivity
  refine ⟨δ/(2*(1+W)), div_pos hd hden, ?_⟩
  intro d g e z x hz hz' hx hsmall hω
  have hs : 0 ≤ ∑ j, x (e j) := sum_nonneg fun j _ => (hx _).1
  have hc := (le_div_iff₀ hden).mp hsmall
  have hn := mul_nonneg hs hW
  have hs2 : (∑ j, x (e j)) ≤ 1/2 := by linarith only [hc, hn, hd2, hs]
  apply h (monomialLabels e) (geomMean z x) (geomMean_nonneg hz hz' hx) _ hω
  · exact (composite_calibrated e hz hz' hx ω hω).trans (by
      change 2 * (∑ j, x (e j)) * W ≤ δ
      linarith only [hc, hs])
  · intro v hv
    exact (marked_mean_le e hz hz' hx hs2 (unit_subset_marked _ hv)).trans
      (by linarith only [hc, hn])

end
end FixedRank.RareCells
