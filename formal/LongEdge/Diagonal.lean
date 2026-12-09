import MovingScale.Diagonal
import TiltBridge.Prefactor

namespace FixedRank.LongEdge
open CompactEdge Conditioned EdgeNormal Extraction Finset Shells
open Concentration (Letters)
noncomputable section

theorem log_eq (a : ℕ) {z : ℝ} {x : Fin 3 → ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1) :
    -Real.log (prefactor a z x) =
      tri a (fun i j => -Real.log (1-x 1^i*(z*x 2^j))) := by
  rw [prefactor, Real.log_prod (fun v _ => (sub_pos.mpr (weightParam_bounds hz hz1 hx v).2).ne'),
    ← sum_neg_distrib, sum_letters]
  refine sum_congr rfl fun v _ => ?_
  have hw : weightParam z x v =
      x 1^(expandLetter v 1)*(z*x 2^(expandLetter v 2)) := by
    rw [weightParam,basisWeight,mon,Fin.prod_univ_three,hx0,one_pow,one_mul]
    ring
  rw [hw]
  rfl

theorem diagonal_step (f : ℕ → ℕ → ℝ) (n : ℕ) :
    tri (n+1) f = tri n f + ∑ j ∈ range (n+1+1), f (n+1-j) j := by
  unfold tri
  rw [sum_range_succ (n:=n+1),sum_range_succ (n:=n+1) (f:=fun j => f (n+1-j) j),
    ← add_assoc,← sum_add_distrib]
  congr 1
  · refine sum_congr rfl fun j hj => ?_
    have hj' := mem_range.mp hj
    rw [show n+1+1-j = (n+1-j)+1 by omega,sum_range_succ]
  · simp

theorem geometric {x ρ : ℝ} (hx : 0 ≤ x) (hr : x ≤ ρ) (hr1 : ρ < 1) (n : ℕ) :
    (∑ j ∈ range n, x^j) ≤ 1/(1-ρ) := by
  rw [le_div_iff₀ (sub_pos.mpr hr1)]
  refine (mul_le_mul_of_nonneg_left (sub_le_sub_left hr 1)
    (sum_nonneg fun j _ => pow_nonneg hx j)).trans ?_
  rw [geom_sum_mul_neg]
  exact sub_le_self _ (pow_nonneg hx _)

theorem diagonal_cost {z q t ρ : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (ht : 0 < t) (hr : t/q ≤ ρ) (hr1 : ρ < 1) {r : ℕ} (hs : q^r ≤ 1/2) :
    (∑ j ∈ range (r+1), -Real.log (1-q^(r-j)*(z*t^j))) ≤ (2/(1-ρ))*q^r := by
  have htq := hr.trans hr1.le
  calc
    _ ≤ ∑ j ∈ range (r+1), 2*q^r*(t/q)^j := by
      refine sum_le_sum fun j hj => ?_
      have hj' := Nat.le_of_lt_succ (mem_range.mp hj)
      have he : q^(r-j)*(z*t^j) = z*(q^r*(t/q)^j) := by
        rw [div_pow,show q^r = q^(r-j)*q^j by rw [← pow_add,Nat.sub_add_cancel hj']]
        field_simp
      have hle : q^(r-j)*(z*t^j) ≤ q^r*(t/q)^j :=
        he.le.trans (mul_le_of_le_one_left (by positivity) hz1.le)
      have hu := hle.trans ((mul_le_of_le_one_right (by positivity)
        (pow_le_one₀ (by positivity) htq)).trans hs)
      exact (MovingScale.neg_log (by positivity) hu).trans
        (by linarith only [hle])
    _ ≤ _ := by
      rw [← mul_sum]
      exact (mul_le_mul_of_nonneg_left (geometric (by positivity) hr hr1 _)
        (by positivity : 0 ≤ 2*q^r)).trans_eq (by ring)

end
end FixedRank.LongEdge
