import Coupling.TargetLimit

/-! Signed factors for two calibrated degree-capped alphabets with the same
fixed rare labels approach one another in relative size, even when the caps,
radii, fugacities and ambient dimensions differ. -/
namespace FixedRank.RareCells
open Finset Extraction Concentration
noncomputable section
variable {n : ℕ}

def LongData (ω : Fin n → ℕ) (a g : ℕ) {d : ℕ} (e : Fin n ↪ Fin (d+1))
    (k : Fin (d+1)) (z₀ v z : ℝ) (x : Fin (d+1) → ℝ) : Prop :=
  a ≤ g ∧ z₀ ≤ z ∧ z < 1 ∧ (∀ i, 0 ≤ x i ∧ x i ≤ 1) ∧ 0 < x k ∧ v ≤ x k ^ a ∧
    ∀ j, (∑ w : Letters d g, (monomialLabels e w j : ℝ)*geomMean z x w) = (ω j : ℝ)

theorem true_poisson_long_limit (j₀ : Fin n) (ω : Fin n → ℕ) (hp : ∀ j, 0 < ω j)
    {v z₀ ε : ℝ} (hv : 0 < v) (hz₀ : 0 < z₀) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ {a g d : ℕ}, N ≤ a →
      ∀ (e : Fin n ↪ Fin (d+1)) (k : Fin (d+1)) (z : ℝ) (x : Fin (d+1) → ℝ),
      LongData ω a g e k z₀ v z x →
      |trueMarginal (g := g) e z x ω - poissonMargin ω| ≤ ε := by
  obtain ⟨δ,hδ,he⟩ := true_poisson_limit j₀ ω hp hε
  obtain ⟨N,hN⟩ := long_line_small ω hv hz₀ hδ
  refine ⟨N, ?_⟩
  intro a g d hNa e k z x h
  obtain ⟨hag,hz,hz',hx,hk,hpow,hω⟩ := h
  exact he e (hz₀.trans_le hz) hz' hx (hN hNa hag e k hz hz' hx hk hpow hω) hω

theorem rare_relative (j₀ : Fin n) (ω : Fin n → ℕ) (hmono : Antitone ω) (hp : ∀ j, 0 < ω j)
    {v z₀ R : ℝ} (hv : 0 < v) (hz₀ : 0 < z₀) (hR : 1 < R) :
    ∃ N : ℕ, ∀ {a₁ g₁ d₁ a₂ g₂ d₂ : ℕ}, N ≤ a₁ → N ≤ a₂ →
      ∀ (e₁ : Fin n ↪ Fin (d₁+1)) (k₁ : Fin (d₁+1)) (z₁ : ℝ) (x₁ : Fin (d₁+1) → ℝ),
      LongData ω a₁ g₁ e₁ k₁ z₀ v z₁ x₁ →
      ∀ (e₂ : Fin n ↪ Fin (d₂+1)) (k₂ : Fin (d₂+1)) (z₂ : ℝ) (x₂ : Fin (d₂+1) → ℝ),
      LongData ω a₂ g₂ e₂ k₂ z₀ v z₂ x₂ →
      trueMarginal (g := g₁) e₁ z₁ x₁ ω ≤ R * trueMarginal (g := g₂) e₂ z₂ x₂ ω := by
  let M := poissonMargin ω
  have hM : 0 < M := poisson_signed_pos ω hmono hp
  have hr : 0 < R := zero_lt_one.trans hR
  let ε := (R-1)*M/(R+1)
  have hden : 0 < R+1 := by positivity
  have hε : 0 < ε := div_pos (mul_pos (sub_pos.mpr hR) hM) hden
  have hid : ε*(R+1) = (R-1)*M := div_mul_cancel₀ _ hden.ne'
  obtain ⟨N,hN⟩ := true_poisson_long_limit j₀ ω hp hv hz₀ hε
  refine ⟨N, ?_⟩
  intro a₁ g₁ d₁ a₂ g₂ d₂ hN₁ hN₂ e₁ k₁ z₁ x₁ h₁ e₂ k₂ z₂ x₂ h₂
  have hA := (abs_le.mp (hN hN₁ e₁ k₁ z₁ x₁ h₁)).2
  have hB := (abs_le.mp (hN hN₂ e₂ k₂ z₂ x₂ h₂)).1
  change _ - M ≤ ε at hA
  change -ε ≤ _ - M at hB
  have hB' := mul_le_mul_of_nonneg_left hB hr.le
  linarith only [hA,hB',hid]

end
end FixedRank.RareCells
