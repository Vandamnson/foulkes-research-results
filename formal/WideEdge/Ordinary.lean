import EdgeTarget.Threshold
import WideEdge.Average
import TiltBridge.Test
import EdgeOrdinary.Comparison

namespace FixedRank.WideEdge
open EdgeOrdinary EdgeTransfer EdgeWall Shells Variation Extraction CompactEdge Finset
noncomputable section

theorem ordinary {ε ρ κ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1)
    (hk : 0 < κ) (hk1 : κ ≤ 1) :
    ∃ T : ℝ, 0 < T ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → (1+κ)*a ≤ (b:ℝ) →
    ∀ l : Shape 2, IsShape a b l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → x 2 ≤ x 1 →
    ε ≤ x 1^(a+1) → ε ≤ z*x 2 → T ≤ (a:ℝ)*Real.sqrt a*(1-x 1) →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    Compare a b l := by
  obtain ⟨c,hc,A,hA⟩ := TiltBridge.target_test hr hr1 hε hk hk1
  let r := (1+ρ)/2
  have hr' : r < 1 := by unfold r; linarith
  have hb0 := sub_pos.mpr hr'
  obtain ⟨B,hB,hmass⟩ := mass_lower hr hr1
  let τ := (1-r)^2*B/2
  have hτ : 0 < τ := by unfold τ; positivity
  obtain ⟨T,hT,N,hN⟩ := WideEdge.discrepancy hε hr hr1 (le_refl 0) hτ
  obtain ⟨M,hM⟩ := EdgeOrdinary.transverse hr1 hε
  obtain ⟨P,hP⟩ := EdgeTarget.threshold hc (mul_pos hτ hT) 4
  refine ⟨T,hT,A+N+M+P+1,?_⟩
  intro a b ha hab l hl z x hz hzr hx0 hx ht htq hq hzt hw hm hi hj
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hz1 := hzr.trans_lt hr1
  have h := hN a b (by omega) l z x hz hzr hx0 hx ht htq hq hzt hw hm hi hj
  have hd := h (fun _ => 1) 1 (by
    simp only [mul_one]
    exact continuous_corrected a b l hz hz1 hx {1}) (fun _ => norm_one.le) (fun ψ => by
      simp only [Complex.ofReal_one,sub_self,norm_zero,zero_mul,le_refl])
  simp only [mul_one] at hd
  have hrat := hM a (by omega) (x 1) (x 2) (hx 1).1 (hx 1).2 hq (hx 2).1.le ht
  have hw0 := (base_bounds (hx 1).1 (hx 1).2 (hx 2).1.le hrat hr').1
  have hg := hmass a ha1 z (x 1) (x 2) hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht
  have he := hP a (by omega)
  rw [show (a:ℝ)^4 = ((a:ℝ)^2*Real.sqrt a)*(a*Real.sqrt a) by
    rw [show ((a:ℝ)^2*Real.sqrt a)*(a*Real.sqrt a) = (a:ℝ)^3*(Real.sqrt a)^2 by ring,
      Real.sq_sqrt ha0.le]; ring] at he
  apply hA a b (by omega) hab l hl z x hz hz1 hx hx0 ht hq hzt {1} (singleton_nonempty _)
    (by intro π hπ i; rw [mem_singleton.mp hπ]; rfl)
  exact EdgeTarget.ordinary_scalar hB (by positivity) (sub_nonneg.mpr (hx 1).2)
    (by positivity : 0 < (1-r)^2) hw0 hg (by positivity) hw he hd

end
end FixedRank.WideEdge
