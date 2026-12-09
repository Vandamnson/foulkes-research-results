import EdgeError.Average

/-! Transfer an estimate on the Gaussian over the principal box
directly to the original coefficient comparison. -/
namespace FixedRank.EdgeError
open EdgeWall Shells Extraction CompactEdge Finset

theorem sufficient {ε ρ κ B : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1)
    (hk : 0 < κ) (hB : 0 < B) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ 2*a → ∀ l : Shape 2, IsShape a b l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) →
    B*width l*Real.sqrt a/(a:ℝ)^6 ≤ (average 3 (proxy a z (x 2) (width l))).re →
    Compare a b l := by

  obtain ⟨N,hN⟩ := discrepancy hε hr hr1 (half_pos hB)
  obtain ⟨M,hM⟩ := EdgeTransfer.sufficient hε hr hr1 hk (half_pos hB)
  refine ⟨N+M,?_⟩
  intro a b ha hab hb l hl z x hz hzr hx0 hx1 hx h2 hq hzt hm hi hj hsc hmain
  refine hM a b (by omega) hab hb l hl z x hz hzr hx0 hx1 hx h2 hq hzt hm hi hj hsc ?_
  have he := hN (a:=a) (by omega) l hl.1 z x hz hzr hx0 hx1 hx h2 hq hzt hm hi hj
  have hd := (abs_le.mp ((Complex.abs_re_le_norm _).trans he)).1
  rw [Complex.sub_re] at hd
  rw [show B*width l*Real.sqrt a/(a:ℝ)^6 = 2*(B/2*width l*Real.sqrt a/(a:ℝ)^6) by ring] at hmain
  linarith only [hd,hmain]

end FixedRank.EdgeError
