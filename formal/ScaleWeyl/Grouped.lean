import ScaleWeyl.Ordinary
import ScaleWeyl.Box

namespace FixedRank.ScaleWeyl
open EdgeOrdinary CompactEdge EdgeTransfer Shells EdgeWall EdgeError Extraction Conditioned Tilt
noncomputable section

def pair (L y : ℝ) : ℂ := ((2*Real.sin (y/2)*Real.sin (L*y/2):ℝ):ℂ)

theorem pair_bound {a : ℕ} (ha : 1 ≤ a) {J L : ℝ} (hj : 0 ≤ J) (hl : 0 ≤ L)
    (ψ : Fin 3 → ℝ) :
    ‖pair L (ψ 1)‖ ≤ L/(a:ℝ)^3*polynomial a J ψ := by
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  rw [pair,Complex.norm_real,Real.norm_eq_abs,div_mul_eq_mul_div,le_div_iff₀ (by positivity)]
  refine (mul_le_mul_of_nonneg_right (sin_pair_bound _ _ hl) (by positivity)).trans ?_
  have hp := (coords (a:=a) hj ψ).2.1
  linarith only [mul_le_mul_of_nonneg_left hp hl,
    mul_nonneg hl (mul_nonneg (pow_nonneg ha0.le 3) (sq_nonneg (ψ 1)))]

theorem grouped {ε K κ : ℝ} (he : 0 < ε) (hK : 0 < K) (hκ : 0 < κ) (D : ℝ) :
    ∃ η : ℝ, 0 < η ∧ η ≤ 1 ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, Antitone l → ∀ (z : ℝ) (x : Fin 3 → ℝ), Control a ε K κ z x →
    x 1 = 1 → width l^2 ≤ D*(a:ℝ)^3 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    (∀ ψ, ‖multiplier a b z x ψ‖ ≤ η) →
    (average 3 (fun ψ => corrected a b l z x swaps ψ * multiplier a b z x ψ)).re ≤
    (average 3 (corrected a b l z x swaps)).re := by
  obtain ⟨B,hB,P,hP⟩ := box_lower hK D
  obtain ⟨η,hη,hη1,N,hN⟩ := ScaleWeyl.discrepancy (K:=K) he hκ hB
  refine ⟨η,hη,hη1,N+P+1,?_⟩
  intro a b ha hab l hl z x H hx1 hD hb hi hj hm
  have hJ : 0 ≤ br (x 2) (a+1) := MovingScale.br_nonneg (H.hx 2).1 _
  have ha1 : 1 ≤ a := by omega
  have hz1 : z < 1 := H.hz2.trans_lt (by norm_num)
  have hL := width_ge l hl
  have hl0 := zero_le_one.trans hL
  let R := fun ψ : Fin 3 → ℝ => pair (width l) (ψ 1)
  have h := hN a (by omega) z x H (width l/(a:ℝ)^3) (by positivity)
    (corrected a b l z x swaps) (multiplier a b z x) (proxy a z (x 2) (width l)) R R
    (continuous_corrected a b l H.hz hz1 H.hx swaps) (continuous_both hab l H.hz hz1 H.hx H.hx0 swaps)
    (continuous_proxy _ _ _ _) hm (fun ψ => by
      rw [EdgeWall.grouped l z x ψ H.hx0 hx1 hb hi hj,centeredProduct,hx1,(at_one _ _ _).1]
      rfl) (fun ψ => by
      rw [hx1,(at_one (x 2) 0 0).2]
      unfold proxy leading gaussian EdgeOrdinary.realPart R pair
      rw [Complex.ofReal_mul,Complex.ofReal_mul]) (fun ψ => by
        have hp := zero_le_one.trans (coords (a:=a) hJ ψ).1
        have hr : ‖R ψ‖ ≤ width l/(a:ℝ)^3*polynomial a (br (x 2) (a+1)) ψ :=
          pair_bound ha1 hJ hl0 ψ
        refine ⟨hr.trans ?_,hr,?_⟩
        · rw [mul_assoc]
          exact le_mul_of_one_le_left (by positivity) (by norm_num)
        · rw [sub_self,norm_zero]
          positivity)
  apply sign h
  rw [hx1,(at_one (x 2) 0 0).2]
  exact hP a (by omega) z (x 2) (width l) H.hz H.hz2 (H.hx 2).1 (H.hx 2).2 H.hJ
    H.hzJ H.hk hL hD

end
end FixedRank.ScaleWeyl
