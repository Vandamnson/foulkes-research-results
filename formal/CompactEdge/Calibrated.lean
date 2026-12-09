import CompactEdge.Ties
import CompactEdge.Uniform
import Shells.Common

/-! A common calibrated product for both Schur coefficients in the
three-row regime with a dense second row and a linear third row.
The real demands may also be the averages within a block of rows. -/
namespace FixedRank.CompactEdge
open Finset Shells Conditioned Extraction
noncomputable section

theorem comparison_data {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ ε ρ κ : ℝ, 0 < ε ∧ 0 < ρ ∧ ρ < 1 ∧ 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ,
    N ≤ a → a < b → (b:ℝ) ≤ (1+κ)*a →
    ∀ l : Fin 3 → ℝ, Antitone l → (∀ i, 0 < l i) → (∑ i, l i) = (b:ℝ)*a →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → l 2 ≤ C*a →
    ∃ (z : ℝ) (x : Fin 3 → ℝ), 0 < z ∧ z ≤ ρ ∧ x 0 = 1 ∧ Antitone x ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧ (∀ i j, l i = l j → x i = x j) ∧
      x 2 ≤ ρ ∧ ε ≤ x 1^(a+1) ∧ ε ≤ z*x 2 ∧
      tri a (weight z (x 1) (x 2)) = b ∧
      tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 ∧
      tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 ∧
      (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) ∧
      (∀ ψ, ‖multiplier a b z x ψ‖ ≤ Real.exp (-κ * ((b-a:ℕ):ℝ))) ∧
      ∀ μ : Shape 2, IsShape a b μ →
      ∀ S : Finset (Equiv.Perm (Fin 3)), S.Nonempty → (∀ π ∈ S, ∀ i, l (π i) = l i) →
      (Compare a b μ ↔
        (average 3 (fun ψ => corrected a b μ z x S ψ * multiplier a b z x ψ)).re ≤
          (average 3 (corrected a b μ z x S)).re) := by
  obtain ⟨ε,ρ,hε,hρ,hρ1,N,hN⟩ := uniform hc hC
  obtain ⟨k,hk,T,hT⟩ := Margin.ternary hε hρ.le hρ1
  refine ⟨ε,ρ,min k 1,hε,hρ,hρ1,lt_min hk zero_lt_one,N+T+1,?_⟩
  intro a b ha hab hb l hl hp hs h1 h2 h3
  have hb' : b ≤ 2*a := by
    have h : (b:ℝ) ≤ 2*(a:ℝ) := hb.trans
      (mul_le_mul_of_nonneg_right (by linarith only [min_le_right k (1:ℝ)]) (Nat.cast_nonneg _))
    exact_mod_cast h
  obtain ⟨z,x,hz,hz1,hx0,hx,hxp,htie,hm,hi,hj⟩ :=
    calibrated (by omega : 0 < a) b l hl hp hs
  have htq := hx (show (1:Fin 3) ≤ 2 by decide)
  obtain ⟨hzr,htr,hqA,hzt⟩ := hN a b (by omega) hab.le hb' z (x 1) (x 2) hz hz1
    (hxp 2).1 htq (hxp 1).2 hm (h1.trans_eq hi.symm) (h2.trans_eq hj.symm) (hj.le.trans h3)
  have hcount : (b:ℝ) ≤ (1+k)*((a+1:ℕ):ℝ) := by
    push_cast
    exact hb.trans (mul_le_mul (add_le_add le_rfl (min_le_left k 1))
      (le_add_of_nonneg_right zero_le_one) (Nat.cast_nonneg _) (by positivity))
  have h := hT (a+1) b (by omega) hab z (x 1) (x 2) hz hzr (hxp 1).1 (hxp 1).2
    (hxp 2).1.le htr hqA hzt ((padded_count hab.le z (x 1) (x 2)).trans hm) hcount
  have hrad := radius_bounds hz hz1 (hxp 1).1 (hxp 1).2 (hxp 2).1.le (hxp 2).2
  have hscalar (r : ℕ) (hr : r ∈ Ioc a b) :
      scalar z (x 1) (x 2) r ≤ Real.exp (-min k 1) := by
    obtain ⟨har,hrb⟩ := mem_Ioc.mp hr
    exact (scalar_le hz (fun j => (hrad r j).2) (h r har hrb)).trans
      (Real.exp_le_exp.mpr (neg_le_neg (min_le_left k 1)))
  refine ⟨z,x,hz,hzr,hx0,hx,hxp,htie,htr,hqA,hzt,hm,hi,hj,hscalar,?_,?_⟩
  · intro ψ
    rw [multiplier,extra,norm_prod]
    calc
      _ ≤ ∏ _r ∈ Ioc a b, Real.exp (-min k 1) := by
        refine prod_le_prod₀ (fun _ _ => norm_nonneg _) fun r hr => ?_
        exact (diagonal_le hz (hrad r) (wave_norm _).le
          (fun j => (angles_norm _ _ r j).le)).trans (hscalar r hr)
      _ = _ := by rw [prod_const,Nat.card_Ioc,← Real.exp_nat_mul,mul_comm]
  · intro μ hμ S hne hS
    exact common_compare hμ hab.le hz hz1 hxp hx0 S hne (fun π hπ i => htie _ _ (hS π hπ i))

end
end FixedRank.CompactEdge
