import Thin.Expansion

/-! The finite Gaussian expansion with the individual factors of each
denominator inverted in the integer power series ring. -/
namespace FixedRank.Thin
open PowerSeries Finset
noncomputable section

def invD (n : ℕ) : PowerSeries ℤ := Ring.inverse (denom X n)

theorem denom_invD (n : ℕ) : denom X n * invD n = 1 :=
  Ring.mul_inverse_cancel _ (denom_unit n)

theorem invD_denom (n : ℕ) : invD n * denom X n = 1 :=
  Ring.inverse_mul_cancel _ (denom_unit n)

theorem gaussian_invD {j a : ℕ} (hj : j ≤ a) :
    gaussian j (a-j) * invD a = invD j * invD (a-j) := by
  have h : gaussian j (a-j) * denom X j * denom X (a-j) = denom X a := by
    rw [gaussian_denoms, Nat.add_sub_of_le hj]
  calc
    gaussian j (a-j) * invD a =
        gaussian j (a-j) * (denom X j * invD j) * (denom X (a-j) * invD (a-j)) * invD a := by
      rw [denom_invD,denom_invD,mul_one,mul_one]
    _ = (gaussian j (a-j) * denom X j * denom X (a-j)) * invD a *
          (invD j * invD (a-j)) := by ac_rfl
    _ = _ := by rw [h,denom_invD,one_mul]

theorem partial_fractions (b a : ℕ) :
    gaussian b a = ∑ j ∈ range (a+1),
      (-1 : PowerSeries ℤ)^j * X^(j*b+j*(j+1)/2) * invD j * invD (a-j) := by
  calc
    gaussian b a = gaussian b a * denom X a * invD a := by
      rw [mul_assoc,denom_invD,mul_one]
    _ = _ := by
      rw [gaussian_expand,Finset.sum_mul]
      refine sum_congr rfl fun j hj => ?_
      have hja : j ≤ a := Nat.le_of_lt_succ (mem_range.mp hj)
      rw [mul_assoc _ (gaussian j (a-j)) (invD a),gaussian_invD hja,← mul_assoc]

end
end FixedRank.Thin
