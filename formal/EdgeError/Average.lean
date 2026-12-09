import EdgeError.Interpolation
import EdgeError.Decay
import EdgeTransfer.Comparison

/-! An arbitrarily small integrated discrepancy at the natural scale
of the grouped signed integral. -/
namespace FixedRank.EdgeError
open EdgeWall EdgeNormal EdgeTransfer Shells CompactEdge Extraction
noncomputable section

def proxy (a : ℕ) (z t L : ℝ) (ψ : Fin 3 → ℝ) : ℂ :=
  (leading a z t L (ψ 0) (ψ 1) (ψ 2):ℂ)

theorem continuous_proxy (a : ℕ) (z t L : ℝ) : Continuous (proxy a z t L) := by
  unfold proxy leading quad tri angle
  fun_prop

theorem discrepancy {ε ρ η : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1) (hη : 0 < η) :
    ∃ N : ℕ, ∀ {a b : ℕ}, N ≤ a → ∀ l : Shape 2, Antitone l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    ‖average 3 (corrected a b l z x swaps) - average 3 (proxy a z (x 2) (width l))‖ ≤
      η*width l*Real.sqrt a/(a:ℝ)^6 := by
  let c := ε^2/600000/2
  have hc : 0 < c := by unfold c; positivity
  obtain ⟨C,hC,h⟩ := EdgeTransfer.pointwise hr hr1
  obtain ⟨K,hK,hint⟩ := EdgeTransfer.integrate hc 3
  have hη' := div_pos hη hK
  obtain ⟨N,hN⟩ := threshold (C:=108*C+6) hη'
  refine ⟨N+2,?_⟩
  intro a b ha l hl z x hz hzr hx0 hx1 hx ht hq hzt hm hi hj
  have ha2 : 2 ≤ a := by omega
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := by exact_mod_cast (show 0 < a by omega)
  have hL := zero_lt_one.trans_le (width_ge l hl)
  have hz1 := hzr.trans_lt hr1
  have hpt := h ha2 l hl z x hz hzr hx0 hx1 hx ht hm hi hj
  let F := fun ψ => corrected a b l z x swaps ψ - proxy a z (x 2) (width l) ψ
  have hh := hint a (by exact_mod_cast ha1) (η/K*width l) ((a:ℝ)^3)
    (by positivity) (by positivity) F
  have he : ‖average 3 F‖ * (a:ℝ)^3 ≤ η/K*width l*K / ((a:ℝ)^2 * Real.sqrt a) := by
    apply hh
    intro ψ hψ
    have hg := EdgeTransfer.global ha2 l hl hz hz1 hx0 hx1 hx hε hq hzt hm hi hj ψ hψ
    have hm' := model_decay ha2 hz hz1 (hx 2).1 (hx 2).2 hε hzt hL.le (ψ 0) (ψ 1) (ψ 2)
    exact envelope ha1 hC hL.le (norm_nonneg (F ψ)) hc hη' (hN a (by omega)) ψ
      (hpt ψ) (difference_decay hg hm')
  rw [← average_sub (continuous_corrected a b l hz hz1 hx swaps) (continuous_proxy _ _ _ _)]
  apply (mul_le_mul_iff_left₀ (by positivity : 0 < (a:ℝ)^3)).mp
  refine he.trans_eq ?_
  have hs := Real.sqrt_pos.mpr ha0
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha0.le]

end
end FixedRank.EdgeError
