import Concentration.Restriction
import Concentration.Transfer

/-! A finite inequality for the two complete homogeneous characters
evaluated on the same positive diagonal with first entry one. -/
namespace FixedRank.Concentration
open Finset

theorem ordinary_character_transfer {d a D h : ℕ} {q δ : ℝ}
    (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a) (y : Fin d → ℝ)
    (hy : ∀ j, 0 ≤ y j ∧ y j ≤ 1) (u : Beta d (a+D)) (hone : betaDegree u = 1)
    (hδ : δ * (a:ℝ)^2 ≤ (h:ℝ) * ((h:ℝ)+1)) :
    Real.exp (δ * q^(4*a) * (min D a : ℕ) / 6) *
      (retainedFraction (a+D) a h q (betaAmp y) betaDegree u *
        charSum (@letterWeight d (a+D) q y) a) ≤
      charSum (@letterWeight d a q y) (a+D) := by
  have hx (i : Beta d (a+D)) : 0 ≤ betaAmp y i ∧ betaAmp y i ≤ 1 := by
    constructor
    · exact prod_nonneg fun j _ => pow_nonneg (hy j).1 _
    · exact prod_le_one₀ (fun j _ => pow_nonneg (hy j).1 _)
        (fun j _ => pow_le_one₀ (hy j).1 (hy j).2)
  have H := character_transfer (D := D) hq hu ha (betaAmp y) hx betaDegree u hone hδ
  rwa [charSum_restrict (le_refl (a+D)) q y a,
    charSum_restrict (Nat.le_add_right a D) q y (a+D)] at H

end FixedRank.Concentration
