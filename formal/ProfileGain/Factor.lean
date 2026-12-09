import Tilt.Scale

/-! A quotient of four geometric sums and the size of its excess over one. -/
namespace FixedRank.ProfileGain
open Tilt Finset
noncomputable section

def ratio (q : ℝ) (A D E : ℕ) : ℝ :=
  br q (A+D) * br q (A+E) / (br q A * br q (A+D+E))

theorem ratio_exact {q : ℝ} (hq : 0 < q) {A : ℕ} (hA : 0 < A) (D E : ℕ) :
    ratio q A D E = 1 + q^A * br q D * br q E / (br q A * br q (A+D+E)) := by
  have hd : 0 < br q A * br q (A+D+E) :=
    mul_pos (br_pos hq hA) (br_pos hq (by omega))
  have hh : br q (A+D) = br q D + q^D * br q A := by
    rw [Nat.add_comm A D, br_add]
  unfold ratio
  apply (div_eq_iff hd.ne').mpr
  rw [add_mul, one_mul, div_mul_cancel₀ _ hd.ne', br_add q A E,
    br_add q (A+D) E, pow_add q A D, hh]
  ring

theorem br_le {q : ℝ} (hq : 0 < q) (hu : q ≤ 1) (n : ℕ) : br q n ≤ n := by
  calc
    _ ≤ ∑ _i ∈ range n, (1:ℝ) := sum_le_sum fun _ _ => pow_le_one₀ hq.le hu
    _ = _ := by simp

theorem br_nn {q : ℝ} (hq : 0 < q) (n : ℕ) : 0 ≤ br q n :=
  sum_nonneg fun i _ => pow_nonneg hq.le i

theorem short_fraction {q : ℝ} (hq : 0 < q) (hu : q ≤ 1) {a A D E : ℕ}
    (he : A+E ≤ 2*a) :
    (min D a:ℕ) * q^a * br q (A+D+E) ≤ 3*(a:ℝ)*br q D := by
  let m := min D a
  have hma : m ≤ a := min_le_right _ _
  have hmD : m ≤ D := min_le_left _ _
  have hpos : 0 ≤ (m:ℝ)*q^a := mul_nonneg (Nat.cast_nonneg _) (pow_nonneg hq.le _)
  have h1 : (m:ℝ)*q^a ≤ a :=
    (mul_le_of_le_one_right (Nat.cast_nonneg _) (pow_le_one₀ hq.le hu)).trans (Nat.cast_le.mpr hma)
  have h2 : (m:ℝ)*q^a ≤ br q D := by
    calc
      _ ≤ (m:ℝ)*q^m := mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hq.le hu hma)
        (Nat.cast_nonneg _)
      _ ≤ br q m := br_lower hq hu m
      _ ≤ br q D := br_mono hq hmD
  have h3 : br q (A+D+E) ≤ br q D + 2*(a:ℝ) := by
    have he' : ((A+E:ℕ):ℝ) ≤ 2*(a:ℝ) := by exact_mod_cast he
    rw [show A+D+E = D+(A+E) by omega, br_add]
    exact add_le_add le_rfl
      ((mul_le_of_le_one_left (br_nn hq _) (pow_le_one₀ hq.le hu)).trans
        ((br_le hq hu _).trans he'))
  change (m:ℝ)*q^a*br q (A+D+E) ≤ _
  calc
    _ ≤ (m:ℝ)*q^a*(br q D + 2*(a:ℝ)) := mul_le_mul_of_nonneg_left h3 hpos
    _ = (m:ℝ)*q^a*br q D + (m:ℝ)*q^a*(2*(a:ℝ)) := mul_add _ _ _
    _ ≤ (a:ℝ)*br q D + br q D*(2*(a:ℝ)) :=
      add_le_add (mul_le_mul_of_nonneg_right h1 (br_nn hq _))
        (mul_le_mul_of_nonneg_right h2 (by positivity))
    _ = _ := by ring

end
end FixedRank.ProfileGain
