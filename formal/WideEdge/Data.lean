import CompactEdge.Ties
import WideEdge.Uniform

/-! Keep just the target calibration. The same estimate covers every degree
between a and a fixed multiple of a. -/
namespace FixedRank.WideEdge
open Finset CompactEdge
noncomputable section

theorem data {c C B : ℝ} (hB : 0 < B) (hc : 0 < c) (hC : 0 < C) :
    ∃ ε ρ : ℝ, 0 < ε ∧ 0 < ρ ∧ ρ < 1 ∧ ∃ N : ℕ, ∀ a b : ℕ,
    N ≤ a → a ≤ b → (b:ℝ) ≤ B*a →
    ∀ l : Fin 3 → ℝ, Antitone l → (∀ i, 0 < l i) → (∑ i, l i) = (b:ℝ)*a →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → l 2 ≤ C*a →
    ∃ (z : ℝ) (x : Fin 3 → ℝ), 0 < z ∧ z ≤ ρ ∧ x 0 = 1 ∧ Antitone x ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧ (∀ i j, l i = l j → x i = x j) ∧
      x 2 ≤ ρ ∧ ε ≤ x 1^(a+1) ∧ ε ≤ z*x 2 ∧
      tri a (weight z (x 1) (x 2)) = b ∧
      tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 ∧
      tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 := by
  obtain ⟨ε,ρ,hε,hρ,hρ1,N,hN⟩ := WideEdge.uniform hB hc hC
  refine ⟨ε,ρ,hε,hρ,hρ1,N+1,?_⟩
  intro a b ha hab hb l hl hp hs h1 h2 h3
  obtain ⟨z,x,hz,hz1,hx0,hx,hxp,htie,hm,hi,hj⟩ :=
    calibrated (by omega : 0 < a) b l hl hp hs
  have htq := hx (show (1:Fin 3) ≤ 2 by decide)
  obtain ⟨hzr,htr,hqA,hzt⟩ := hN a b (by omega) hab hb z (x 1) (x 2) hz hz1
    (hxp 2).1 htq (hxp 1).2 hm (h1.trans_eq hi.symm) (h2.trans_eq hj.symm) (hj.le.trans h3)
  exact ⟨z,x,hz,hzr,hx0,hx,hxp,htie,htr,hqA,hzt,hm,hi,hj⟩

end
end FixedRank.WideEdge
