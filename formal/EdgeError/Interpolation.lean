import EdgeTransfer.Integrate

/-! Combine a small central error with a uniform tail bound. -/
namespace FixedRank.EdgeError
noncomputable section

def poly (x y w : ℝ) := (1+x^2)*(1+y^2)*(1+w^2)

theorem basic (x y w : ℝ) :
    1 ≤ poly x y w ∧ y^2 ≤ poly x y w ∧ |x|+|y|+|w| ≤ 3*poly x y w := by
  let P := poly x y w
  have h (u : ℝ) : |u| ≤ 1+u^2 := by nlinarith [sq_nonneg (|u|-1),sq_abs u]
  have hp (u : ℝ) : 1 ≤ 1+u^2 := le_add_of_nonneg_right (sq_nonneg _)
  have hx : 1+x^2 ≤ P :=
    (le_mul_of_one_le_right (by positivity) (hp y)).trans
      (le_mul_of_one_le_right (by positivity) (hp w))
  have hy : 1+y^2 ≤ P :=
    (le_mul_of_one_le_left (by positivity) (hp x)).trans
      (le_mul_of_one_le_right (by positivity) (hp w))
  have hw : 1+w^2 ≤ P :=
    le_mul_of_one_le_left (by positivity) (one_le_mul_of_one_le_of_one_le (hp x) (hp y))
  exact ⟨(hp x).trans hx,(le_add_of_nonneg_left zero_le_one).trans hy,show _ ≤ 3*P by
    linarith only [hx,hy,hw,h x,h y,h w]⟩

theorem combine {U P L E s C η : ℝ} (hu : 0 ≤ U) (hp : 1 ≤ P) (hl : 0 ≤ L)
    (he : 0 ≤ E) (hs : 0 < s) (hc : 0 < C) (hη : 0 < η)
    (hsmall : U*s ≤ C*L*P^4) (hlarge : U ≤ 4*L*P*E^2)
    (hsave : 4*C ≤ η^2*s) : U ≤ η*L*P^3*E := by
  have hp0 := zero_lt_one.trans_le hp
  have hb : U^2*s ≤ (η*L*P^3*E)^2*s := by
    calc
      _ = U*s*U := by ring
      _ ≤ C*L*P^4*(4*L*P*E^2) := mul_le_mul hsmall hlarge hu (by positivity)
      _ = (4*C)*P^5*(L^2*E^2) := by ring
      _ ≤ (η^2*s)*P^6*(L^2*E^2) := mul_le_mul_of_nonneg_right
        (mul_le_mul hsave (pow_le_pow_right₀ hp (by decide : 5 ≤ 6))
          (by positivity) (by positivity)) (by positivity)
      _ = _ := by ring
  exact le_of_sq_le_sq ((mul_le_mul_iff_left₀ hs).mp hb) (by positivity)

theorem threshold {C η : ℝ} (hη : 0 < η) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → 4*C ≤ η^2*Real.sqrt a := by
  obtain ⟨N,hN⟩ := exists_nat_gt ((4*C/η^2)^2)
  refine ⟨N,fun a ha => ?_⟩
  have h := hN.trans_le (Nat.cast_le.mpr ha)
  rw [mul_comm (η^2),← div_le_iff₀ (sq_pos_of_pos hη)]
  exact le_of_sq_le_sq (by rw [Real.sq_sqrt (Nat.cast_nonneg a)]; exact h.le)
    (Real.sqrt_nonneg _)

end
end FixedRank.EdgeError


namespace FixedRank.EdgeError
open EdgeTransfer EdgeNormal
noncomputable section

theorem central {a C L d U y P : ℝ} (ha : 1 ≤ a) (hC : 0 < C) (hl : 0 ≤ L)
    (hd : 0 ≤ d) (hp : 1 ≤ P) (hy : a^3*y^2 ≤ P)
    (hr : Real.sqrt a*d ≤ 3*P)
    (hu : U ≤ (L*y^2/2)*(C*(a+1)*d^3*4+4*d)) :
    U*a^3*Real.sqrt a ≤ (108*C+6)*L*P^4 := by
  have ha0 := zero_lt_one.trans_le ha
  have hp0 := zero_lt_one.trans_le hp
  have h3 : (a+1)*d^3*Real.sqrt a ≤ 2*(3*P)^3 := by
    calc
      _ ≤ (2*a)*d^3*Real.sqrt a := by gcongr; linarith
      _ = 2*(Real.sqrt a*d)^3 := by
        rw [mul_pow, pow_succ (Real.sqrt a) 2,Real.sq_sqrt ha0.le]
        ring
      _ ≤ _ := by gcongr
  have hb : (C*(a+1)*d^3*4+4*d)*Real.sqrt a ≤ (216*C+12)*P^3 := by
    have hP := le_self_pow₀ hp (by decide : 3 ≠ 0)
    linarith only [mul_le_mul_of_nonneg_left h3 hC.le,hr,hP]
  calc
    _ ≤ (L*y^2/2)*(C*(a+1)*d^3*4+4*d)*a^3*Real.sqrt a := by gcongr
    _ = L/2*(a^3*y^2)*((C*(a+1)*d^3*4+4*d)*Real.sqrt a) := by ring
    _ ≤ L/2*P*((216*C+12)*P^3) := by gcongr
    _ = _ := by ring

theorem envelope {a : ℕ} (ha : 1 ≤ a) {C L U c η : ℝ} (hC : 0 < C)
    (hl : 0 ≤ L) (hu : 0 ≤ U) (hc : 0 < c) (hη : 0 < η)
    (hsave : 4*(108*C+6) ≤ η^2*Real.sqrt a) (ψ : Fin 3 → ℝ)
    (hsmall : U ≤ (L*(ψ 1)^2/2)*(C*((a:ℝ)+1)*(distance a (ψ 0) (ψ 1) (ψ 2))^3*4+
      4*(|ψ 1|+|ψ 2|)))
    (hlarge : U ≤ 4*L*(ψ 1)^2 *
      Real.exp (-c*a*((ψ 0)^2+(ψ 2)^2+min (((a:ℝ)*ψ 1)^2) 1))^2) :
    U*(a:ℝ)^3 ≤ η*L * ∏ i, kernel a c (scales a i) (ψ i) 3 := by
  let x := Real.sqrt a*ψ 0
  let y := (a:ℝ)*Real.sqrt a*ψ 1
  let w := Real.sqrt a*ψ 2
  let P := poly x y w
  let E := Real.exp (-c*a*((ψ 0)^2+(ψ 2)^2+min (((a:ℝ)*ψ 1)^2) 1))
  have ha1 : (1:ℝ) ≤ a := by exact_mod_cast ha
  have ha0 := zero_lt_one.trans_le ha1
  obtain ⟨hp,hy,hr⟩ := basic x y w
  have hy' : (a:ℝ)^3*(ψ 1)^2 ≤ P := by
    rw [show (a:ℝ)^3*(ψ 1)^2 = y^2 by
      unfold y
      rw [mul_pow,mul_pow,Real.sq_sqrt ha0.le]
      ring]
    exact hy
  let d := distance a (ψ 0) (ψ 1) (ψ 2)
  have hd : 0 ≤ d := by unfold d distance; positivity
  have hr' : Real.sqrt a*d ≤ 3*P := by
    refine le_trans (le_of_eq ?_) hr
    unfold d distance x y w
    simp only [abs_mul, abs_of_nonneg (Real.sqrt_nonneg _),abs_of_pos ha0]
    ring
  have hd' : |ψ 1|+|ψ 2| ≤ d := by
    unfold d distance
    linarith only [abs_nonneg (ψ 0),le_mul_of_one_le_left (abs_nonneg (ψ 1)) ha1]
  have hs := central (y:=ψ 1) (U:=U) ha1 hC hl hd hp hy' hr'
    (hsmall.trans (mul_le_mul_of_nonneg_left (add_le_add le_rfl
      (mul_le_mul_of_nonneg_left hd' (by norm_num))) (by positivity)))
  have hg : U*(a:ℝ)^3 ≤ 4*L*P*E^2 := by
    refine (mul_le_mul_of_nonneg_right hlarge (by positivity : 0 ≤ (a:ℝ)^3)).trans ?_
    calc
      _ = 4*L*((a:ℝ)^3*(ψ 1)^2)*E^2 := by unfold E; ring
      _ ≤ _ := by gcongr
  refine (combine (by positivity) hp hl (show 0 ≤ E from (Real.exp_pos _).le)
    (Real.sqrt_pos.mpr ha0) (by positivity) hη hs hg hsave).trans ?_
  refine (mul_le_mul_of_nonneg_left (exp_bound ha0 hc (ψ 0) (ψ 1) (ψ 2))
    (show 0 ≤ η*L*P^3 by have : 0 < P := zero_lt_one.trans_le hp; positivity)).trans_eq ?_
  rw [Fin.prod_univ_three]
  change η*L*P^3*_ = η*L*(kernel a c (Real.sqrt a) (ψ 0) 3 *
    kernel a c (a*Real.sqrt a) (ψ 1) 3 * kernel a c (Real.sqrt a) (ψ 2) 3)
  unfold P poly x y w kernel
  simp only [mul_pow]
  ac_rfl

end
end FixedRank.EdgeError
