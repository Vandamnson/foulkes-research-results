import ScaleWeyl.Discrepancy
import ScaleWeyl.Mass

namespace FixedRank.ScaleWeyl
open EdgeOrdinary CompactEdge EdgeTransfer Shells Extraction Conditioned Tilt
noncomputable section

theorem sign {X Y V : ℂ} {d : ℝ} (he : ‖X-Y-V‖ ≤ d) (hv : d ≤ V.re) :
    Y.re ≤ X.re := by
  have h := (Complex.abs_re_le_norm _).trans he
  rw [Complex.sub_re,Complex.sub_re] at h
  linarith only [(abs_le.mp h).1,hv]

theorem ordinary {ε K κ : ℝ} (he : 0 < ε) (hK : 0 < K) (hκ : 0 < κ) :
    ∃ η T : ℝ, 0 < η ∧ η ≤ 1 ∧ 0 < T ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (l : Shape 2) (z : ℝ) (x : Fin 3 → ℝ), Control a ε K κ z x →
    T ≤ (a:ℝ)*Real.sqrt a*(1-x 1) →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    (∀ ψ, ‖multiplier a b z x ψ‖ ≤ η) →
    (average 3 (fun ψ => corrected a b l z x {1} ψ * multiplier a b z x ψ)).re ≤
    (average 3 (corrected a b l z x {1})).re := by
  obtain ⟨B,hB,hmass⟩ := ScaleWeyl.mass_lower hK
  obtain ⟨η,hη,hη1,N,hN⟩ := ScaleWeyl.discrepancy (K:=K) he hκ hB
  refine ⟨η,3/η,hη,hη1,by positivity,N+1,?_⟩
  intro a b ha hab l z x H hT hb hi hj hm
  let J := br (x 2) (a+1)
  have hJ : 1 ≤ J := le_trans (by norm_num : (1:ℝ) ≤ 8) H.hJ
  have hj0 := zero_lt_one.trans_le hJ
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hz1 : z < 1 := H.hz2.trans_lt (by norm_num)
  have hq0 := sub_nonneg.mpr (H.hx 1).2
  have hbase := base_pos (H.hx 1).1 (H.hx 1).2 hj0 hκ H.hsep
  let A := (1-x 1)*base (x 1) (x 2)
  have hA : 0 ≤ A := mul_nonneg hq0 hbase.le
  let V := fun ψ => (A:ℂ)*gaussian a z (x 1) (x 2) ψ
  have hV : Continuous V := by
    unfold V gaussian EdgeOrdinary.realPart EdgeNormal.quad tri EdgeNormal.angle
    fun_prop
  have hs : 3 ≤ η*(1-x 1)*(a*Real.sqrt a) := by
    linarith only [(div_le_iff₀ hη).mp hT]
  have h := hN a (by omega) z x H (1-x 1) hq0 (corrected a b l z x {1})
    (multiplier a b z x) V (fun ψ => 1-(x 1:ℂ)*wave (ψ 1)) (fun _ => ((1-x 1:ℝ):ℂ))
    (continuous_corrected a b l H.hz hz1 H.hx {1}) (continuous_both hab l H.hz hz1 H.hx H.hx0 {1})
    hV hm (fun ψ => by
      rw [EdgeOrdinary.ordinary l z x ψ H.hx0 hb hi hj,roots,factor]
      ac_rfl) (fun ψ => by
      unfold V A
      rw [Complex.ofReal_mul]
      ac_rfl)
    (ordinary_root hj0.le (H.hx 1).1 (H.hx 1).2 hη hη1 hs)
  apply sign h
  have hg : B ≤ (average 3 (gaussian a z (x 1) (x 2))).re * ((a:ℝ)^2*Real.sqrt a*J) :=
    hmass a ha1 z (x 1) (x 2) H.hz H.hz2 (H.hx 1).1 (H.hx 1).2 (H.hx 2).1 (H.hx 2).2 hJ H.hk
  unfold V
  rw [average_const_mul,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
  change B*A / ((a:ℝ)^2*Real.sqrt a*J) ≤ _
  rw [div_le_iff₀ (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left hg hA]

end
end FixedRank.ScaleWeyl
