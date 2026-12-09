import BinaryTilt.Moments
import EdgeNormal.Joint

/-! Express the logarithm of the reciprocal normalization as a sum by lines. -/
namespace FixedRank.TiltBridge
open BinaryTilt CompactEdge Conditioned EdgeNormal Extraction Finset
open Concentration (Letters)
noncomputable section

def shells (z t : ℝ) (j : ℕ) := z*t^(j+1)

theorem prefactor_log (a : ℕ) {z : ℝ} {x : Fin 3 → ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1) :
    -Real.log (prefactor a z x) =
      cost (x 1) z (a+1) + ∑ j ∈ range a, cost (x 1) (shells z (x 2) j) (a-j) := by
  let f := fun i j : ℕ => -Real.log (1-z*x 2^j*x 1^i)
  have h : -Real.log (prefactor a z x) = tri a f := by
    rw [prefactor, Real.log_prod (fun v _ => (sub_pos.mpr (weightParam_bounds hz hz1 hx v).2).ne'),
      ← sum_neg_distrib, sum_letters]
    refine sum_congr rfl fun v _ => ?_
    have hw : weightParam z x v =
        z * x 2^(expandLetter v 2) * x 1^(expandLetter v 1) := by
      rw [weightParam,basisWeight,mon,Fin.prod_univ_three,hx0,one_pow,one_mul]
      ring
    rw [hw]
    rfl
  rw [h,tri,sum_range_succ',add_comm]
  simp only [BinaryTilt.cost,f,shells,pow_zero,mul_one,Nat.sub_zero,Nat.succ_sub_succ_eq_sub]

end
end FixedRank.TiltBridge
