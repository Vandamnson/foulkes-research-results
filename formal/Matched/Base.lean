import Tilt.Real
import Tilt.Brackets

/-! The ratio of Gaussian factors for the zero transverse vector.
Each of the k removed rows contributes one geometric-sum quotient. -/
namespace FixedRank.Matched
open Tilt Finset

private theorem falling (q : ℝ) {n k : ℕ} (hk : k ≤ n) :
    (∏ i ∈ range k, br q (n-i)) * fac q (n-k) = fac q n := by
  induction k with
  | zero => simp
  | succ k ih =>
    have he : n-k = n-(k+1)+1 := by omega
    have hf : fac q (n-k) = fac q (n-(k+1)) * br q (n-k) := by
      calc
        _ = fac q (n-(k+1)+1) := congrArg (fac q) he
        _ = _ := (fac_succ q _).trans (by rw [← he])
    rw [prod_range_succ, mul_assoc, mul_comm (br q (n-k)), ← hf]
    exact ih (by omega)

theorem base_ratio {q : ℝ} (hq : 0 < q) {a k : ℕ} (hk : k ≤ a) (D : ℕ) :
    realG q (a+D-k) a / realG q (a-k) (a+D) =
      ∏ i ∈ range k, (br q (a-i+D) / br q (a-i)) := by
  let N := ∏ i ∈ range k, br q (a-i+D)
  let Z := ∏ i ∈ range k, br q (a-i)
  have hZ : Z * fac q (a-k) = fac q a := falling q hk
  have hN : N * fac q (a+D-k) = fac q (a+D) := by
    have he : N = ∏ i ∈ range k, br q (a+D-i) := by
      refine prod_congr rfl fun i hi => ?_
      have hik := mem_range.mp hi
      exact congrArg (br q) (by omega)
    rw [he]
    exact falling q (by omega)
  have hZpos : 0 < Z := by
    apply prod_pos
    intro i hi
    have hik := mem_range.mp hi
    exact br_pos hq (by omega)
  have hg := gaussian_fac q (realG q) (realG_zero_left q) (realG_zero_right q) (realG_step q)
  have heq : realG q (a+D-k) a * fac q (a+D-k) * fac q a =
      realG q (a-k) (a+D) * fac q (a-k) * fac q (a+D) := by
    rw [hg, hg, show a+D-k+a = a-k+(a+D) by omega]
  rw [prod_div_distrib]
  change realG q (a+D-k) a / realG q (a-k) (a+D) = N / Z
  apply (div_eq_div_iff (realG_pos hq _ _).ne' hZpos.ne').mpr
  apply mul_right_cancel₀ (mul_pos (fac_pos hq (a+D-k)) (fac_pos hq (a-k))).ne'
  calc
    _ = realG q (a+D-k) a * fac q (a+D-k) * (Z * fac q (a-k)) := by ac_rfl
    _ = realG q (a-k) (a+D) * fac q (a-k) * fac q (a+D) := by rw [hZ, heq]
    _ = _ := by rw [← hN]; ac_rfl

end FixedRank.Matched
