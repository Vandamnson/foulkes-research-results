import Concentration.Monomials
import Concentration.Box

/-! Transfer the geometric bounds on exponent vectors to the finite
alphabet of nonzero transverse monomials. -/
namespace FixedRank.Concentration
open Finset
variable {d g : ℕ}

private def betaCoords : Beta d g ↪ (Fin d → ℕ) where
  toFun β i := (β.val i).val
  inj' := by
    intro β γ h
    exact Subtype.ext (funext fun i => Fin.ext (congrFun h i))

private theorem beta_majorant {r : ℝ} (y : Fin d → ℝ) (hy : ∀ i, 0 ≤ y i ∧ y i ≤ r)
    (s : Finset (Beta d g)) :
    (∑ β ∈ s, betaAmp y β) ≤ ∑ t ∈ s.map betaCoords, r^(∑ i, t i) := by
  rw [sum_map]
  refine sum_le_sum fun β _ => ?_
  calc
    _ ≤ ∏ i : Fin d, r^(β.val i).val :=
      prod_le_prod₀ (fun i _ => pow_nonneg (hy i).1 _)
        (fun i _ => pow_le_pow_left₀ (hy i).1 (hy i).2 _)
    _ = _ := by rw [prod_pow_eq_pow_sum]; rfl

theorem betaAmp_sum (g : ℕ) {p : ℝ} (hp : 0 ≤ p) (hl : p < 1) (y : Fin d → ℝ)
    (hy : ∀ i, 0 ≤ y i ∧ y i ≤ p) :
    (∑ β : Beta d g, betaAmp y β) ≤ (1/(1-p))^d :=
  (beta_majorant y hy univ).trans (geometric_box hp hl _)

theorem betaAmp_tail (g h : ℕ) {p : ℝ} (hp : 0 ≤ p) (hl : p < 1) (y : Fin d → ℝ)
    (hy : ∀ i, 0 ≤ y i ∧ y i ≤ p^2) :
    (∑ β : Beta d g with h < betaDegree β, betaAmp y β) ≤ p^h*(1/(1-p))^d := by
  apply (beta_majorant y hy _).trans
  apply geometric_tail hp hl
  intro t ht
  obtain ⟨β, hβ, rfl⟩ := mem_map.mp ht
  exact (mem_filter.mp hβ).2.le

theorem cells_card_le (d g : ℕ) :
    Fintype.card (Cells g (@betaDegree d g)) ≤ (g+1)^(d+1) := by
  let f (c : Cells g (@betaDegree d g)) : Fin (d+1) → Fin (g+1) := (lettersEquiv d g c).val
  have hf : Function.Injective f := Subtype.val_injective.comp (lettersEquiv d g).injective
  simpa only [Fintype.card_fun, Fintype.card_fin] using Fintype.card_le_of_injective f hf

end FixedRank.Concentration
