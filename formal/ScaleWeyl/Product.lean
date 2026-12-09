import ScaleWeyl.Pair

namespace FixedRank.ScaleWeyl

theorem product_bound {Z G R S T M : ℂ} {P E η h B : ℝ}
    (hp : 1 ≤ P) (he : 0 ≤ E) (hη : 0 < η) (hh : 0 ≤ h) (hb : 0 ≤ B)
    (hz : ‖Z‖ ≤ E) (hg : ‖G‖ ≤ E) (hd : ‖Z-G‖ ≤ η*P^2*E)
    (hr : ‖R‖ ≤ 2*h*P) (hs : ‖S‖ ≤ h*P) (hrs : ‖R-S‖ ≤ η*h*P)
    (ht : ‖T‖ ≤ 4*B*P^2) (htb : ‖T-(B:ℂ)‖ ≤ 3*η*B*P^2)
    (hm : ‖M‖ ≤ η) :
    ‖Z*R*T - Z*R*T*M - G*S*(B:ℂ)‖ ≤ (23*η*(h*B))*P^5*E := by
  have hp0 := zero_lt_one.trans_le hp
  let L := η*(h*B)*P^5*E
  have t1 : ‖(Z-G)*R*T‖ ≤ 8*L := by
    rw [norm_mul,norm_mul]
    refine (mul_le_mul (mul_le_mul hd hr (norm_nonneg _) (by positivity))
      ht (norm_nonneg _) (by positivity)).trans_eq ?_
    unfold L
    ring
  have t2 : ‖G*(R-S)*T‖ ≤ 4*L := by
    rw [norm_mul,norm_mul]
    refine (mul_le_mul (mul_le_mul hg hrs (norm_nonneg _) he)
      ht (norm_nonneg _) (by positivity)).trans ?_
    unfold L
    linarith only [mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hp (by decide : 3 ≤ 5))
      (by positivity : 0 ≤ η*h*B*E)]
  have t3 : ‖G*S*(T-(B:ℂ))‖ ≤ 3*L := by
    rw [norm_mul,norm_mul]
    refine (mul_le_mul (mul_le_mul hg hs (norm_nonneg _) he)
      htb (norm_nonneg _) (by positivity)).trans ?_
    unfold L
    linarith only [mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hp (by decide : 3 ≤ 5))
      (by positivity : 0 ≤ η*h*B*E)]
  have t4 : ‖Z*R*T*M‖ ≤ 8*L := by
    rw [norm_mul,norm_mul,norm_mul]
    refine (mul_le_mul (mul_le_mul (mul_le_mul hz hr (norm_nonneg _) he)
      ht (norm_nonneg _) (by positivity)) hm (norm_nonneg _) (by positivity)).trans ?_
    unfold L
    linarith only [mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hp (by decide : 3 ≤ 5))
      (by positivity : 0 ≤ η*h*B*E)]
  rw [show Z*R*T - Z*R*T*M - G*S*(B:ℂ) =
    ((Z-G)*R*T + G*(R-S)*T) + (G*S*(T-(B:ℂ)) - Z*R*T*M) by ring]
  refine (norm_add_le _ _).trans ((add_le_add ((norm_add_le _ _).trans (add_le_add t1 t2))
    ((norm_sub_le _ _).trans (add_le_add t3 t4))).trans_eq ?_)
  unfold L
  ring

end FixedRank.ScaleWeyl
