import RareCells.Calibrated
import RareCells.Witness
import Concentration.TiltLine

/-! One line of monomials forces the calibrated rare radii to be small.
Neither a lower bound on an individual rare radius nor a cell count hypothesis
is needed. The result controls the rare marginal with Poisson permutation weights. -/
namespace FixedRank.RareCells
open Finset Concentration Extraction
noncomputable section
variable {n d g : ℕ}

theorem radius_sum_witness (e : Fin n ↪ Fin (d+1)) (k : Fin (d+1)) {z : ℝ}
    {x : Fin (d+1) → ℝ} (hz : 0 < z) (hz' : z < 1) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1)
    (ω : Fin n → ℕ)
    (hω : ∀ j, (∑ v : Letters d g, (monomialLabels e v j : ℝ) * geomMean z x v) = (ω j : ℝ)) :
    z * Tilt.br (x k) g * (∑ j, x (e j)) ≤ ∑ j, (ω j : ℝ) := by
  rw [mul_sum]
  exact sum_le_sum fun j _ => (witness_bound hz hz' hx (e j) k).trans_eq (hω j)

theorem long_line_small (ω : Fin n → ℕ) {v z₀ ε : ℝ}
    (hv : 0 < v) (hz₀ : 0 < z₀) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ {a g d : ℕ}, N ≤ a → a ≤ g →
      ∀ (e : Fin n ↪ Fin (d+1)) (k : Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ},
      z₀ ≤ z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) →
      0 < x k → v ≤ x k ^ a →
      (∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ) * geomMean z x w) = (ω j : ℝ)) →
      (∑ j, x (e j)) ≤ ε := by
  let W := ∑ j, (ω j : ℝ)
  have hden : 0 < z₀ * v * ε := by positivity
  obtain ⟨N,hN⟩ := exists_nat_gt (W/(z₀*v*ε))
  refine ⟨N, ?_⟩
  intro a g d hNa hag e k z x hzz hz' hx hk hpow hω
  have ha : W < (a:ℝ) * (z₀*v*ε) :=
    (div_lt_iff₀ hden).mp (lt_of_lt_of_le hN (by exact_mod_cast hNa))
  have hbr := (mul_le_mul_of_nonneg_left hpow (Nat.cast_nonneg a)).trans
    (br_power_le hk (hx k).2 hag)
  have hprod : z₀ * ((a:ℝ)*v) ≤ z * Tilt.br (x k) g :=
    mul_le_mul hzz hbr (mul_nonneg (Nat.cast_nonneg _) hv.le) (hz₀.trans_le hzz).le
  have hS : 0 ≤ ∑ j, x (e j) := sum_nonneg fun j _ => (hx _).1
  have hle := (mul_le_mul_of_nonneg_right hprod hS).trans
    (radius_sum_witness e k (hz₀.trans_le hzz) hz' hx ω hω)
  by_contra! h
  have hgap := mul_le_mul_of_nonneg_left h.le
    (mul_nonneg hz₀.le (mul_nonneg (Nat.cast_nonneg a) hv.le))
  change _ ≤ W at hle
  linarith only [ha, hle, hgap]

theorem monomial_marginal_long (j₀ : Fin n) (ω : Fin n → ℕ)
    (hmono : Antitone ω) (hp : ∀ j, 0 < ω j) {v z₀ : ℝ} (hv : 0 < v) (hz₀ : 0 < z₀) :
    ∃ N : ℕ, ∀ {a g d : ℕ}, N ≤ a → a ≤ g →
      ∀ (e : Fin n ↪ Fin (d+1)) (k : Fin (d+1)) {z : ℝ} {x : Fin (d+1) → ℝ},
      z₀ ≤ z → z < 1 → (∀ i, 0 ≤ x i ∧ x i ≤ 1) →
      0 < x k → v ≤ x k ^ a →
      (∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ) * geomMean z x w) = (ω j : ℝ)) →
      poissonMargin ω / 4 ≤ monomialMarginal (g := g) e z x ω := by
  obtain ⟨ε,hε,he⟩ := monomial_marginal_small j₀ ω hmono hp
  obtain ⟨N,hN⟩ := long_line_small ω hv hz₀ hε
  refine ⟨N, ?_⟩
  intro a g d hNa hag e k z x hzz hz' hx hk hpow hω
  exact he e (hz₀.trans_le hzz) hz' hx (hN hNa hag e k hzz hz' hx hk hpow hω) hω

end
end FixedRank.RareCells
