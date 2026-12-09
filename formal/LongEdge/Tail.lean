import LongEdge.Diagonal

namespace FixedRank.LongEdge
open CompactEdge Conditioned Finset
noncomputable section

theorem deficit {a : ℕ} {θ q : ℝ} (hq : 0 < q) (hθ : q^a ≤ θ) :
    1-θ ≤ (a:ℝ)*(1-q) := by
  have h := one_add_mul_le_pow (by linarith only [hq] : -2 ≤ q-1) a
  rw [show 1+(q-1) = q by ring] at h
  linarith only [h,hθ]

theorem series_bound {a : ℕ} {θ q : ℝ} (hq : 0 < q) (hθ : q^a ≤ θ)
    (hθ1 : θ < 1) (d : ℕ) : (∑ i ∈ range d, q^i) ≤ (a:ℝ)/(1-θ) := by
  rw [le_div_iff₀ (sub_pos.mpr hθ1)]
  refine (mul_le_mul_of_nonneg_left (deficit hq hθ)
    (sum_nonneg fun j _ => pow_nonneg hq.le j)).trans ?_
  rw [mul_left_comm,geom_sum_mul_neg]
  exact mul_le_of_le_one_right (Nat.cast_nonneg _) (sub_le_self _ (by positivity))

theorem log_tail {m b : ℕ} (hm : m ≤ b) {z ρ : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz1 : z < 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1)
    (hr : x 2/x 1 ≤ ρ) (hr1 : ρ < 1) (hs : x 1^m ≤ 1/2) :
    -Real.log (prefactor b z x) ≤ -Real.log (prefactor m z x) +
      (2/(1-ρ))*x 1^m*(∑ i ∈ range (b-m), x 1^i) := by
  let q := x 1
  have hq : 0 < q := (hx 1).1
  have hq1 : q ≤ 1 := (hx 1).2
  have hρ := sub_pos.mpr hr1
  rw [log_eq b hz hz1 hx hx0,log_eq m hz hz1 hx hx0]
  induction b,hm using Nat.le_induction with
  | base => simp
  | succ b hb ih =>
    rw [diagonal_step,show b+1-m = b-m+1 by omega,sum_range_succ (n:=b-m),mul_add,← add_assoc]
    refine add_le_add ih ?_
    have hp := pow_le_pow_of_le_one hq.le hq1 (show m ≤ b+1 by omega)
    refine (diagonal_cost hz hz1 hq (hx 2).1 hr hr1 (hp.trans hs)).trans ?_
    rw [mul_assoc (2/(1-ρ)) (x 1^m),← pow_add,Nat.add_sub_of_le hb]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hq.le hq1 (Nat.le_succ b))
      (by positivity)

theorem extension {ρ θ δ : ℝ} (hr1 : ρ < 1) (hθ : 0 < θ) (hθ1 : θ < 1) (hd : 0 < δ) :
    ∃ P : ℕ, ∀ a b J : ℕ, P ≤ J → J*a ≤ b → ∀ (z : ℝ) (x : Fin 3 → ℝ),
      0 < z → z < 1 → (∀ i, 0 < x i ∧ x i ≤ 1) → x 0 = 1 →
      x 2/x 1 ≤ ρ → x 1^a ≤ θ →
      prefactor (J*a) z x ≤ prefactor b z x * Real.exp (δ*a) := by
  let C := (2/(1-ρ))/(1-θ)
  have hc : 0 < C := div_pos (div_pos (by norm_num) (sub_pos.mpr hr1)) (sub_pos.mpr hθ1)
  obtain ⟨P,hP⟩ := exists_pow_lt_of_lt_one (by positivity : 0 < min (1/2:ℝ) (δ/C)) hθ1
  refine ⟨P,?_⟩
  intro a b J hj hb z x hz hz1 hx hx0 hr hqa
  have hq := (hx 1).1
  have hq1 := (hx 1).2
  have hs : x 1^(J*a) ≤ min (1/2:ℝ) (δ/C) := by
    rw [Nat.mul_comm,pow_mul]
    exact (pow_le_pow_left₀ (pow_nonneg hq.le _) hqa J).trans
      ((pow_le_pow_of_le_one hθ.le hθ1.le hj).trans hP.le)
  have h := log_tail hb hz hz1 hx hx0 hr hr1 (hs.trans (min_le_left _ _))
  have hcost : 2/(1-ρ)*x 1^(J*a)*(∑ i ∈ range (b-J*a), x 1^i) ≤ δ*a := by
    have hρ := sub_pos.mpr hr1
    refine (mul_le_mul_of_nonneg_left (series_bound hq hqa hθ1 _)
      (by positivity : 0 ≤ 2/(1-ρ)*x 1^(J*a))).trans ?_
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right
      ((le_div_iff₀ hc).mp (hs.trans (min_le_right _ _))) (Nat.cast_nonneg a))
    unfold C
    ring
  have hp := prefactor_pos b hz hz1 hx
  rw [← Real.log_le_log_iff (prefactor_pos _ hz hz1 hx) (mul_pos hp (Real.exp_pos _)),
    Real.log_mul hp.ne' (Real.exp_pos _).ne',Real.log_exp]
  linarith only [h,hcost]

end
end FixedRank.LongEdge
