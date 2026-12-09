import EdgeOrdinary.Average

/-! Measure variation on the a scale directly. This does not restrict
the count b, which may be much larger than the degree a. -/
namespace FixedRank.WideEdge
open EdgeOrdinary EdgeTransfer EdgeNormal CompactEdge EdgeError Shells Extraction Conditioned Variation
noncomputable section

theorem discrepancy {ε ρ K τ : ℝ} (hε : 0 < ε) (hr : 0 ≤ ρ) (hr1 : ρ < 1)
    (hK : 0 ≤ K) (hτ : 0 < τ) :
    ∃ T : ℝ, 0 < T ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a →
    ∀ (l : Shape 2) (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z ≤ ρ → x 0 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → x 2 ≤ ρ → x 2 ≤ x 1 →
    ε ≤ x 1^(a+1) → ε ≤ z*x 2 → T ≤ (a:ℝ)*Real.sqrt a*(1-x 1) →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    ∀ (M : (Fin 3 → ℝ) → ℂ) (m : ℝ),
      Continuous (fun ψ => corrected a b l z x {1} ψ * M ψ) →
      (∀ ψ, ‖M ψ‖ ≤ 1) → (∀ ψ, ‖M ψ - (m:ℂ)‖ ≤ K*size a ψ) →
      ‖average 3 (fun ψ => corrected a b l z x {1} ψ * M ψ) -
        ((base (x 1) (x 2)*m:ℝ):ℂ) * average 3 (EdgeOrdinary.gaussian a z (x 1) (x 2))‖ ≤
          τ*(1-x 1)/((a:ℝ)^2*Real.sqrt a) := by
  let c := ε^2/600000/2
  have hc : 0 < c := by unfold c; positivity
  obtain ⟨H,hH,hint⟩ := integrate hc 3
  obtain ⟨C,hC,h⟩ := EdgeNormal.approximation hr hr1
  let η := τ/((25+6*K)*H)
  have hη : 0 < η := by unfold η; positivity
  obtain ⟨N,hN⟩ := threshold (C:=54*C) hη
  obtain ⟨R,hR⟩ := exists_nat_gt ((1/η)^2)
  refine ⟨1/η,by positivity,N+R+2,?_⟩
  intro a b ha l z x hz hzr hx0 hx ht htq hq hzt hw hb hi hj M m hcon hm hmm
  have ha2 : 2 ≤ a := by omega
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
  have ha0 := zero_lt_one.trans_le ha1
  have hs : 1 ≤ η*Real.sqrt a := by
    rw [mul_comm,← div_le_iff₀ hη]
    apply le_of_sq_le_sq _ (Real.sqrt_nonneg _)
    rw [Real.sq_sqrt ha0.le]
    exact hR.le.trans (Nat.cast_le.mpr (by omega : R ≤ a))
  have hw' : 1 ≤ η*((a:ℝ)*Real.sqrt a)*(1-x 1) := by
    rw [mul_assoc,mul_comm,← div_le_iff₀ hη]
    exact hw
  let F := fun ψ => corrected a b l z x {1} ψ * M ψ -
    ((base (x 1) (x 2)*m:ℝ):ℂ) * EdgeOrdinary.gaussian a z (x 1) (x 2) ψ
  have hq0 := sub_nonneg.mpr (hx 1).2
  have he := hint a ha1 ((25+6*K)*η*(1-x 1)) 1 (by positivity) zero_lt_one F
  have hpoint (ψ : Fin 3 → ℝ) (hψ : ∀ i, |ψ i| ≤ Real.pi) :
      ‖F ψ‖*1 ≤ (25+6*K)*η*(1-x 1)*∏ i, kernel a c (scales a i) (ψ i) 3 := by
    let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
    have hφ : φ 0 = 0 := rfl
    have h1 : φ 1 = ψ 1 := rfl
    have h2 : φ 2 = ψ 2 := rfl
    let E := Real.exp (-c*a*((ψ 0)^2+(ψ 2)^2+min (((a:ℝ)*ψ 1)^2) 1))
    have hE : 0 ≤ E := (Real.exp_pos _).le
    have hE1 : E ≤ 1 := Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonpos_of_nonneg (mul_nonpos_of_nonpos_of_nonneg
        (neg_nonpos.mpr hc.le) (Nat.cast_nonneg _))
        (add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _))
          (le_min (sq_nonneg _) zero_le_one)))
    have hE2 : E^2 = Real.exp (-(ε^2/600000)*a*((ψ 0)^2+(ψ 2)^2+min (((a:ℝ)*ψ 1)^2) 1)) := by
      rw [sq E]
      unfold E c
      rw [← Real.exp_add]
      congr 1
      ring
    have hJ : ‖centeredProduct a z x ψ‖ ≤ E^2 := by
      rw [centeredProduct,norm_mul,wave_norm,one_mul,hE2]
      exact EdgeEnergy.joint_decay ha2 hz (hzr.trans_lt hr1) hx hx0 hε hq hzt (hψ 0) hφ
        (hψ 1) (hψ 2)
    have hG : |EdgeOrdinary.realPart a z (x 1) (x 2) ψ| ≤ E^2 := by
      have hl := EdgeWall.lower ha2 hz (hzr.trans_lt hr1) (hx 1).1 (hx 1).2 (hx 2).1
        (hx 2).2 hε hq hzt (ψ 0) (ψ 1) (ψ 2)
      rw [EdgeOrdinary.realPart,abs_of_pos (Real.exp_pos _),hE2,Real.exp_le_exp]
      have hu := mul_le_mul_of_nonneg_left (min_le_left (((a:ℝ)*ψ 1)^2) 1)
        (by positivity : 0 ≤ ε^2*a)
      linarith only [hl,hu,show 0 ≤ ε^2*a*((ψ 0)^2+((a:ℝ)*ψ 1)^2+(ψ 2)^2) by positivity]
    have happrox := h a z (ψ 0) x φ hz hzr hx0 hx ht hφ
    rw [h1,h2] at happrox
    have hloc := local_bound (by omega : 1 ≤ a) (by omega : a ≤ 2*a) hC hK hη (hx 1).1 (hx 1).2
      (hx 2).1.le htq hE hE1 hG (hN a (by omega)) hs hw' ψ hJ (hm ψ) happrox (hmm ψ)
    unfold F EdgeOrdinary.gaussian
    rw [mul_one,ordinary l z x ψ hx0 hb hi hj,← Complex.ofReal_mul,
      mul_comm (base (x 1) (x 2)*m),← mul_assoc]
    refine hloc.trans ?_
    refine (mul_le_mul_of_nonneg_left (exp_bound ha0 hc (ψ 0) (ψ 1) (ψ 2))
      (by unfold poly; positivity : 0 ≤ (25+6*K)*η*(1-x 1)*
        (poly (Real.sqrt a*ψ 0) (a*Real.sqrt a*ψ 1) (Real.sqrt a*ψ 2))^3)).trans_eq ?_
    rw [Fin.prod_univ_three]
    simp only [kernel,poly,scales,Matrix.cons_val_zero,Matrix.cons_val_one,Matrix.cons_val_two,mul_pow]
    ac_rfl
  have hfinal := he hpoint
  rw [mul_one] at hfinal
  have hg : Continuous (EdgeOrdinary.gaussian a z (x 1) (x 2)) := by
    unfold EdgeOrdinary.gaussian EdgeOrdinary.realPart quad tri angle
    fun_prop
  rw [← average_const_mul,← average_sub (G:=fun ψ => ((base (x 1) (x 2)*m:ℝ):ℂ) * EdgeOrdinary.gaussian a z (x 1) (x 2) ψ) hcon (continuous_const.mul hg)]
  refine hfinal.trans_eq ?_
  unfold η
  have hpos : 0 < 25+6*K := by positivity
  field_simp

end
end FixedRank.WideEdge
