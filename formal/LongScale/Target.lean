import LongScale.Lower
import LongEdge.Ratio
namespace FixedRank.LongScale
open ScaleWeyl EdgeOrdinary CompactEdge EdgeTransfer Shells Extraction Conditioned Tilt
noncomputable section

theorem target {ε K κ δ : ℝ} (hd : 0 < δ) (he : 0 < ε) (hK : 0 < K) (hκ : 0 < κ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a →
    ∀ (l : Shape 2) (z : ℝ) (x : Fin 3 → ℝ), Control a ε K κ z x →
    δ ≤ (1-x 1)*a →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    Real.exp (-(1:ℝ)*a) ≤
    (average 3 (corrected a b l z x {1})).re := by
  obtain ⟨B,hB,hmass⟩ := ScaleWeyl.mass_lower hK
  obtain ⟨η,hη,hη1,N,hN⟩ := ScaleWeyl.discrepancy (K:=K) he hκ (half_pos hB)
  obtain ⟨M,hM⟩ := loss hB hd hκ
  obtain ⟨P,hP⟩ := exists_nat_gt ((3/(η*δ))^2)
  refine ⟨N+M+P+1,?_⟩
  intro a b ha l z x H hg hb hi hj
  let J := br (x 2) (a+1)
  have hJ : 1 ≤ J := le_trans (by norm_num : (1:ℝ) ≤ 8) H.hJ
  have hj0 := zero_lt_one.trans_le hJ
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hz1 : z < 1 := H.hz2.trans_lt (by norm_num)
  have hq0 := sub_nonneg.mpr (H.hx 1).2
  have hbase := base_pos (H.hx 1).1 (H.hx 1).2 hj0 hκ H.hsep
  let A := (1-x 1)*ScaleWeyl.base (x 1) (x 2)
  have hA : 0 ≤ A := mul_nonneg hq0 hbase.le
  let V := fun ψ => (A:ℂ)*gaussian a z (x 1) (x 2) ψ
  have hV : Continuous V := by
    unfold V gaussian EdgeOrdinary.realPart EdgeNormal.quad tri EdgeNormal.angle
    fun_prop
  have hs : 3 ≤ η*(1-x 1)*(a*Real.sqrt a) := by
    have h : 3/(η*δ) ≤ Real.sqrt a :=
      (Real.le_sqrt (by positivity) ha0.le).mpr (hP.le.trans (Nat.cast_le.mpr (by omega)))
    linarith only [(div_le_iff₀ (mul_pos hη hd)).mp h,
      mul_le_mul_of_nonneg_left hg (mul_nonneg hη.le (Real.sqrt_nonneg a))]
  have h := hN a (by omega) z x H (1-x 1) hq0 (corrected a b l z x {1})
    (fun _ => 0) V (fun ψ => 1-(x 1:ℂ)*wave (ψ 1)) (fun _ => ((1-x 1:ℝ):ℂ))
    (continuous_corrected a b l H.hz hz1 H.hx {1}) (by simp only [mul_zero]; exact continuous_const)
    hV (fun _ => by rw [norm_zero]; exact hη.le) (fun ψ => by
      rw [EdgeOrdinary.ordinary l z x ψ H.hx0 hb hi hj,roots,ScaleWeyl.factor]
      ac_rfl) (fun ψ => by
      unfold V A
      rw [Complex.ofReal_mul]
      ac_rfl)
    (ordinary_root hj0.le (H.hx 1).1 (H.hx 1).2 hη hη1 hs)
  have hav : average 3 (fun _ => (0:ℂ)) = 0 := by
    simpa only [zero_mul] using average_const_mul (0:ℂ) (fun _ : Fin 3 → ℝ => (1:ℂ))
  simp only [mul_zero,hav,sub_zero] at h
  have hmass' : B ≤ (average 3 (gaussian a z (x 1) (x 2))).re * ((a:ℝ)^2*Real.sqrt a*J) :=
    hmass a ha1 z (x 1) (x 2) H.hz H.hz2 (H.hx 1).1 (H.hx 1).2 (H.hx 2).1 (H.hx 2).2 hJ H.hk
  have hh := (abs_le.mp ((Complex.abs_re_le_norm _).trans h)).1
  unfold V at hh
  rw [average_const_mul,Complex.sub_re,Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,
    zero_mul,sub_zero,← neg_div,div_le_iff₀ (by positivity : 0 < (a:ℝ)^2*Real.sqrt a*J)] at hh
  have he := hM a (by omega) (1-x 1) (ScaleWeyl.base (x 1) (x 2)) J hg
    (factors (H.hx 1).1 (H.hx 1).2 hj0 hκ H.hsep) hj0
    (ScaleBox.width_upper ha1 (H.hx 2).1 (H.hx 2).2)
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (a:ℝ)^2*Real.sqrt a*J)
  unfold J at hmass' he ⊢
  unfold A at hA hh
  linarith only [he,hh,mul_le_mul_of_nonneg_left hmass' hA]

end
end FixedRank.LongScale
