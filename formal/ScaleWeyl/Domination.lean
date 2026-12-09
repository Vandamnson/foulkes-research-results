import ScaleWeyl.Plane

namespace FixedRank.ScaleWeyl
open RealBox Tilt EdgeError
noncomputable section

def rate : ℝ := 1/14155776000000

theorem rate_pos : 0 < rate := by unfold rate; norm_num

theorem domination {a : ℕ} (ha : 8 ≤ a) {z t : ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (ht : 0 < t) (ht1 : t ≤ 1)
    (hJ : 8 ≤ br t (a+1)) (hzJ : 1/4 ≤ z*br t (a+1)) (p : Space) :
    unsigned a z t p ≤ radial a (br t (a+1)) (3*rate) p := by
  have hq := ScaleBox.coercive ha hz hz2 zero_lt_one le_rfl ht ht1 (ε:=1) zero_lt_one
    (by simp) hJ hzJ p.2.2 p.1 p.2.1
  unfold unsigned radial radius rate
  exact Real.exp_le_exp.mpr (by linarith only [hq])

theorem signed_le {a : ℕ} (ha : 8 ≤ a) {z t L : ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (ht : 0 < t) (ht1 : t ≤ 1)
    (hJ : 8 ≤ br t (a+1)) (hzJ : 1/4 ≤ z*br t (a+1)) (hl : 0 ≤ L) (p : Space) :
    let J := br t (a+1)
    |signed a z t L p| * (a:ℝ)^3 * (1+radius a J p) ≤
      L*(1+1/rate)^2 * radial a J rate p := by
  let J := br t (a+1)
  have hc := rate_pos
  have hm := radius_nonneg J (Nat.cast_nonneg a) p
  have hy : |2*Real.sin (p.1/2)*Real.sin (L*p.1/2)| *(a:ℝ)^3 ≤ L*(1+radius a J p) := by
    refine (mul_le_mul_of_nonneg_right (EdgeWall.sin_pair_bound L p.1 hl)
      (pow_nonneg (Nat.cast_nonneg a) 3)).trans ?_
    linarith only [mul_le_mul_of_nonneg_left (vertical_le J (Nat.cast_nonneg a) p) hl,hl,
      mul_nonneg hl hm]
  have hd := domination ha hz hz2 ht ht1 hJ hzJ p
  unfold signed density
  rw [abs_mul,abs_of_pos (Real.exp_pos _),mul_right_comm _ (Real.exp _) _]
  refine (mul_le_mul_of_nonneg_right (mul_le_mul hy hd (Real.exp_pos _).le
    (by positivity)) (by positivity : 0 ≤ 1+radius a J p)).trans ?_
  calc
    _ = L*((1+radius a J p)^2*Real.exp (-(3*rate)*radius a J p)) := by unfold radial J; ring
    _ ≤ _ := by
      rw [mul_assoc L ((1+1/rate)^2)]
      exact mul_le_mul_of_nonneg_left (absorb hc hm) hl

end
end FixedRank.ScaleWeyl
