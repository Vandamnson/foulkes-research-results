import EdgeOrdinary.Average
import EdgeOrdinary.Mass
import EdgeOrdinary.Radii

/-! The uniform multiplier margin dominates both ordinary Gaussian
approximation errors once the first gap is sufficiently large. -/
namespace FixedRank.EdgeOrdinary
open EdgeTransfer EdgeWall Shells Variation Extraction CompactEdge Finset
noncomputable section

theorem transfer {B A R W β η m τ : ℝ} {G X Y : ℂ}
    (hB : 0 < B) (hA : 0 < A) (hR : 0 ≤ R) (hβ : 0 ≤ β) (hW : R*β ≤ W)
    (hη : 0 < η) (hm : m ≤ 1-η) (hτ : 2*τ ≤ η*β*B)
    (hg : B ≤ G.re*A)
    (hx : ‖X-((W*1:ℝ):ℂ)*G‖ ≤ τ*R/A)
    (hy : ‖Y-((W*m:ℝ):ℂ)*G‖ ≤ τ*R/A) :
    Y.re ≤ X.re := by
  have hh := (abs_le.mp ((Complex.abs_re_le_norm _).trans hx)).1
  have hi := (abs_le.mp ((Complex.abs_re_le_norm _).trans hy)).2
  simp only [Complex.sub_re, Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,
    zero_mul,sub_zero,mul_one] at hh hi
  have hge : 0 ≤ G.re := nonneg_of_mul_nonneg_left (hB.le.trans hg) hA
  have h1 : 2*(τ*R/A) ≤ (1-m)*W*G.re := by
    rw [← mul_div_assoc,div_le_iff₀ hA]
    calc
      _ ≤ η*β*B*R := by rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right hτ hR
      _ = η*(R*β)*B := by ring
      _ ≤ (1-m)*W*(G.re*A) :=
        mul_le_mul (mul_le_mul (by linarith) hW (by positivity) (by linarith)) hg hB.le
          (mul_nonneg (by linarith) ((mul_nonneg hR hβ).trans hW))
      _ = _ := by ring
  linarith only [hh,hi,h1]

theorem comparison {ε ρ κ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1) (hk : 0 < κ) :
    ∃ T : ℝ, 0 < T ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ 2*a →
    ∀ (l : Shape 2) (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → x 2 ≤ x 1 →
    ε ≤ x 1^(a+1) → ε ≤ z*x 2 → T ≤ (a:ℝ)*Real.sqrt a*(1-x 1) →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    (∀ r ∈ Ioc a b, scalar z (x 1) (x 2) r ≤ Real.exp (-κ)) →
    (∀ ψ, ‖multiplier a b z x ψ‖ ≤ 1) →
    (average 3 (fun ψ => corrected a b l z x {1} ψ * multiplier a b z x ψ)).re ≤
      (average 3 (corrected a b l z x {1})).re := by
  let η := 1-Real.exp (-κ)
  have hη : 0 < η := sub_pos.mpr (Real.exp_lt_one_iff.mpr (neg_neg_of_pos hk))
  let r := (1+ρ)/2
  have hr' : r < 1 := by unfold r; linarith
  have hb0 := sub_pos.mpr hr'
  obtain ⟨B,hB,hmass⟩ := mass_lower hr hr1
  obtain ⟨K,hK,hv⟩ := Variation.variation hr hr1 hk
  let τ := η*(1-r)^2*B/2
  have hτ : 0 < τ := by unfold τ; positivity
  obtain ⟨T,hT,N,hN⟩ := discrepancy hε hr hr1 hK.le hτ
  obtain ⟨M,hM⟩ := transverse hr1 hε
  refine ⟨T,hT,N+M+1,?_⟩
  intro a b ha hab hb l z x hz hzr hx0 hx ht htq hq hzt hw hc hi hj hsc hmu
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hz1 := hzr.trans_lt hr1
  have h := hN a b (by omega) hb l z x hz hzr hx0 hx ht htq hq hzt hw hc hi hj
  obtain ⟨_,hm,hmm⟩ := hv a b hab z x hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht hsc
  have htarget := h (fun _ => 1) 1 (by
    simp only [mul_one]
    exact continuous_corrected a b l hz hz1 hx {1}) (fun _ => norm_one.le) (fun ψ => by
      rw [Complex.ofReal_one,sub_self,norm_zero]
      unfold size
      positivity)
  simp only [mul_one] at htarget
  have hs := h (multiplier a b z x) _ (continuous_both hab.le l hz hz1 hx hx0 {1}) hmu hmm
  have hrat := hM a (by omega) (x 1) (x 2) (hx 1).1 (hx 1).2 hq (hx 2).1.le ht
  have hw0 := (base_bounds (hx 1).1 (hx 1).2 (hx 2).1.le hrat hr').1
  have hmass' := hmass a ha1 z (x 1) (x 2) hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht
  exact transfer hB (by positivity) (sub_nonneg.mpr (hx 1).2) (sq_nonneg _) hw0 hη
    (hm.trans_eq (sub_sub_cancel _ _).symm) (by unfold τ; exact le_of_eq (by ring))
    hmass' (by rw [mul_one]; exact htarget) hs

end
end FixedRank.EdgeOrdinary
