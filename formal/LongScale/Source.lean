import LongEdge.Diagonal
import ScaleWeyl.Control

namespace FixedRank.LongScale
open ScaleWeyl Tilt CompactEdge Conditioned Finset
noncomputable section

theorem finite_sum {x u v : ℝ} (hx : 0 < x) (hu : 0 < u) (hv : 0 < v)
    (h : u ≤ (1-x)*v) (n : ℕ) : br x n ≤ v/u := by
  rw [le_div_iff₀ hu]
  refine (mul_le_mul_of_nonneg_left h (MovingScale.br_nonneg hx _)).trans ?_
  rw [← mul_assoc,br,geom_sum_mul_neg]
  exact mul_le_of_le_one_left hv.le (sub_le_self _ (by positivity))

theorem total_cost {a : ℕ} {ε K κ z δ : ℝ} {x : Fin 3 → ℝ} (H : Control a ε K κ z x)
    (ha : 0 < a) (hk : 0 < κ) (hd : 0 < δ) (hg : δ ≤ (1-x 1)*a) (b : ℕ) :
    Real.exp (-(2*K/(δ*κ))*a) ≤ prefactor b z x := by
  let J := br (x 2) (a+1)
  have hj : 0 < J := lt_of_lt_of_le (by norm_num : (0:ℝ) < 8) H.hJ
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hq := H.hx 1
  have ht := H.hx 2
  have hq0 := hq.1
  have ht0 := ht.1
  have hz := H.hz
  have hz1 : z < 1 := H.hz2.trans_lt (by norm_num)
  have hsep : κ ≤ (1-x 2)*J := H.hsep.trans
    (mul_le_mul_of_nonneg_right (sub_le_sub hq.2 (le_refl (x 2))) hj.le)
  have hcost : -Real.log (prefactor b z x) ≤ 2*K/(δ*κ)*a := by
    rw [LongEdge.log_eq b hz hz1 H.hx H.hx0]
    unfold tri
    calc
      _ ≤ ∑ j ∈ range (b+1), (a:ℝ)/δ * (2*(z*x 2^j)) := by
        refine sum_le_sum fun j _ => ?_
        refine le_trans ?_ (mul_le_mul_of_nonneg_right
          (finite_sum hq.1 hd ha0 hg (b+1-j)) (by positivity : 0 ≤ 2*(z*x 2^j)))
        rw [br,sum_mul]
        refine sum_le_sum fun i _ => ?_
        have hp : x 1^i*(z*x 2^j) ≤ 1/2 :=
          (mul_le_of_le_one_left (by positivity) (pow_le_one₀ hq.1.le hq.2)).trans
            ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.1.le ht.2)).trans H.hz2)
        exact (MovingScale.neg_log (by positivity) hp).trans_eq (by ring)
      _ = (a:ℝ)/δ * (2*(z*br (x 2) (b+1))) := by rw [br,mul_sum,mul_sum,mul_sum]
      _ ≤ (a:ℝ)/δ * (2*(z*(J/κ))) := by
        exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left (finite_sum ht.1 hk hj hsep _) hz.le) (by norm_num))
          (by positivity)
      _ = 2*(z*J)/(δ*κ)*a := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_left H.hk (by norm_num)) (by positivity)) ha0.le
  rw [← Real.log_le_log_iff (Real.exp_pos _) (prefactor_pos b hz hz1 H.hx),Real.log_exp]
  linarith only [hcost]

theorem powers {a m : ℕ} (hm : 2*a ≤ m) {D z p P : ℝ}
    (hz : 0 < z) (hz1 : z ≤ 1)
    (hsmall : z ≤ Real.exp (-(D+1))) (hp : p ≤ 1) (hP : Real.exp (-D*a) ≤ P) :
    p*z^m ≤ P*z^a*Real.exp (-(1:ℝ)*a) := by
  have hz0 : 0 ≤ z := hz.le
  have h1 : z^(m-a) ≤ z^a := pow_le_pow_of_le_one hz0 hz1 (by omega)
  have h2 : z^a ≤ Real.exp (-(D+1))^a := pow_le_pow_left₀ hz0 hsmall a
  have h3 : Real.exp (-(D+1))^a = Real.exp (-D*a) * Real.exp (-(1:ℝ)*a) := by
    rw [← Real.exp_nat_mul, ← Real.exp_add]
    congr 1
    ring
  have hm' : z^m = z^a * z^(m-a) := by
    rw [← pow_add]
    congr 1
    omega
  have hza : 0 ≤ z^a := pow_nonneg hz0 a
  have hzm : 0 ≤ z^m := pow_nonneg hz0 m
  have hE : 0 ≤ Real.exp (-(1:ℝ)*a) := (Real.exp_pos _).le
  calc p*z^m ≤ 1*z^m := mul_le_mul_of_nonneg_right hp hzm
    _ = z^a * z^(m-a) := by rw [one_mul, hm']
    _ ≤ z^a * (Real.exp (-D*a) * Real.exp (-(1:ℝ)*a)) := by
        apply mul_le_mul_of_nonneg_left _ hza
        rw [← h3]
        exact h1.trans h2
    _ ≤ z^a * (P * Real.exp (-(1:ℝ)*a)) := by
        apply mul_le_mul_of_nonneg_left _ hza
        exact mul_le_mul_of_nonneg_right hP hE
    _ = P*z^a*Real.exp (-(1:ℝ)*a) := by ring

end
end FixedRank.LongScale
