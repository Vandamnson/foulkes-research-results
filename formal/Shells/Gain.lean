import Shells.Product

/-! The entire extra product is exponentially small in the difference
of the degrees, uniformly on all Fourier angles. -/
namespace FixedRank.Shells
open Finset Margin
noncomputable section

def extra (a b : ℕ) (z q t : ℝ) (w : ℂ) (u : ℕ → ℕ → ℂ) : ℂ :=
  ∏ r ∈ Ioc a b, diagonal z q t r w (u r)

theorem gain {c ρ : ℝ} (hc : 0 < c) (hr : 0 ≤ ρ) (hr1 : ρ < 1) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b →
    ∀ z q t : ℝ, 0 < z → z ≤ ρ → 0 < q → q ≤ 1 → 0 ≤ t → t ≤ ρ →
      c ≤ q^(a+1) → c ≤ z*t →
      (∑ j ∈ range (b+1), total q (z*t^j) (a+1-j)) = (b:ℝ) →
      (b:ℝ) ≤ (1+κ)*((a+1:ℕ):ℝ) →
      ∀ (w : ℂ) (u : ℕ → ℕ → ℂ), ‖w‖ ≤ 1 → (∀ r j, ‖u r j‖ ≤ 1) →
        ‖extra a b z q t w u‖ ≤ Real.exp (-κ * ((b-a:ℕ):ℝ)) := by
  obtain ⟨κ,hκ,N,h⟩ := ternary hc hr hr1
  refine ⟨κ,hκ,N,?_⟩
  intro a b ha hab z q t hz hzr hq hq1 ht htr hqA hzt hm hb w u hw hu
  have hlog := h (a+1) b (by omega) hab z q t hz hzr hq hq1 ht htr hqA hzt hm hb
  have hp := radius_bounds hz (hzr.trans_lt hr1) hq hq1 ht (htr.trans hr1.le)
  rw [extra,norm_prod]
  calc
    _ ≤ ∏ _r ∈ Ioc a b, Real.exp (-κ) := by
      refine prod_le_prod₀ (fun _ _ => norm_nonneg _) ?_
      intro r hmem
      obtain ⟨har,hrb⟩ := mem_Ioc.mp hmem
      exact (diagonal_le hz (hp r) hw (hu r)).trans
        (scalar_le hz (fun j => (hp r j).2) (hlog r har hrb))
    _ = _ := by rw [prod_const, Nat.card_Ioc, ← Real.exp_nat_mul, mul_comm]

end
end FixedRank.Shells
