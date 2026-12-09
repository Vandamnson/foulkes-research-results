import MovingScale.Multiplier
import MovingScale.Gap
import CompactEdge.Ties
import WideEdge.Slopes

/-! A calibrated common integral for a growing third row. The count
and separation constants are chosen before the desired multiplier bound. -/
namespace FixedRank.MovingScale
open Finset CompactEdge Shells Tilt Extraction
noncomputable section

theorem data {c B : ℝ} (hB : 0 < B) (hc : 0 < c) :
    ∃ ε K η : ℝ, 0 < ε ∧ 0 < K ∧ 0 < η ∧
    ∀ δ L : ℝ, 0 < δ → δ ≤ 1 → 0 < L → ∃ D : ℝ, 0 < D ∧
    ∀ a b : ℕ, 0 < a → a < b → (b:ℝ) ≤ B*a →
    ∀ l : Fin 3 → ℝ, Antitone l → (∀ i, 0 < l i) → (∑ i, l i) = (b:ℝ)*a →
      c*(a:ℝ)^2 ≤ l 1 → D*(a:ℝ) ≤ l 2 → l 2 ≤ η*(a:ℝ)^2 →
    ∃ (z : ℝ) (x : Fin 3 → ℝ), 0 < z ∧ z ≤ 1/2 ∧ x 0 = 1 ∧ Antitone x ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧ (∀ i j, l i = l j → x i = x j) ∧
      ε ≤ x 1^(a+1) ∧ L ≤ br (x 2) (a+1) ∧
      1/4 ≤ z*br (x 2) (a+1) ∧ z*br (x 2) (a+1) ≤ K ∧
      ε/2 ≤ (x 1-x 2)*br (x 2) (a+1) ∧
      tri a (weight z (x 1) (x 2)) = b ∧
      tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 ∧
      tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 ∧
      (∀ ψ, ‖multiplier a b z x ψ‖ ≤ δ) ∧
      ∀ μ : Shape 2, IsShape a b μ →
      ∀ S : Finset (Equiv.Perm (Fin 3)), S.Nonempty → (∀ π ∈ S, ∀ i, l (π i) = l i) →
      (Compare a b μ ↔
        (average 3 (fun ψ => corrected a b μ z x S ψ * multiplier a b z x ψ)).re ≤
          (average 3 (corrected a b μ z x S)).re) := by
  let ε := Real.exp (-(2*B)/c)
  have he : 0 < ε := Real.exp_pos _
  refine ⟨ε,2*B/ε,ε*c/4,he,by positivity,by positivity,?_⟩
  intro δ L hd hd1 hL
  obtain ⟨D,hD,h⟩ := shrink hB he hd hd1
  refine ⟨max D (2*B*L),hD.trans_le (le_max_left _ _),?_⟩
  intro a b ha hab hb l hl hp hs h1 h2 h3
  obtain ⟨z,x,hz,hz1,hx0,hx,hxp,htie,hm,hi,hj⟩ := calibrated ha b l hl hp hs
  have hq := hxp 1
  have ht := hxp 2
  have htq := hx (show (1:Fin 3) ≤ 2 by decide)
  have ha0 : (0:ℝ) < a := Nat.cast_pos.mpr ha
  have hs1 : l 2 ≤ (a:ℝ)*b := by
    rw [Fin.sum_univ_three] at hs
    linarith only [hp 0,hp 1,hs]
  have hh := first_moment hz hz1 hq.1 hq.2 ht.1 ht.2 a
  rw [hi,hm] at hh
  have hqa : ε ≤ x 1^(a+1) := WideEdge.power_lower_of_pos hc hq.1 hq.2
    ((mul_le_mul_of_nonneg_left h1 (sub_nonneg.mpr hq.2)).trans hh) hb ha
  have hd' := mul_le_mul_of_nonneg_right (le_max_left D (2*B*L)) ha0.le
  obtain ⟨hz2,hmu⟩ := h a b ha hab hb z x hz hz1 hxp hqa hm (l 2) hj.symm hs1 (hd'.trans h2)
  have hg := gap hz hz2 ht.1 htq hq.2 hqa ((hp 1).trans_eq hi.symm) (by
    rw [hi,hj]; linarith only [h3,mul_le_mul_of_nonneg_left h1 he.le])
  have hlow := lower_budget hz hz2 hq.1 hq.2 ht.1 ht.2 ha
    ((Nat.cast_le.mpr hab.le).trans_eq hm.symm)
  have hhigh := budget hB he hz hz1 hq.1 hq.2 ht.1 ht.2 hqa (hm.le.trans hb)
  have hv : L ≤ br (x 2) (a+1) := by
    have hlast := last_moment hz hz1 hq.1 hq.2 ht.1 ht.2 a
    rw [hm,hj] at hlast
    have hj' := width_floor ht.1 ht.2 hs1 hlast (Nat.cast_nonneg _)
    have hx' := (mul_le_mul_of_nonneg_right (le_max_right D (2*B*L)) ha0.le).trans h2
    apply le_of_mul_le_mul_left _ (show 0 < 2*B*a by positivity)
    linarith only [hx',hj',mul_le_mul_of_nonneg_right hb (br_nonneg ht.1 (a+1))]
  refine ⟨z,x,hz,hz2,hx0,hx,hxp,htie,hqa,hv,hlow,hhigh,hg,hm,hi,hj,hmu,?_⟩
  intro μ hμ S hne hS
  exact common_compare hμ hab.le hz hz1 hxp hx0 S hne (fun π hπ i => htie _ _ (hS π hπ i))

end
end FixedRank.MovingScale
