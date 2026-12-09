import SourceMode.Concavity
import SourceMode.Mode
import SourceMode.Size
import SourceMode.Truncated

/-! An elementary conditioning inequality with a polynomial factor.
The source alphabet contains one cell of weight one in addition to xs. -/
namespace FixedRank.SourceMode
variable {xs : List ℝ} {a : ℕ}

/-- z is the ratio of the two consecutive complete homogeneous coefficients. -/
noncomputable def radius (xs : List ℝ) (a : ℕ) := coeffs xs (a-1) / coeffs xs a

theorem radius_spec (hg : Good xs) (ha : 0 < a) :
    0 < radius xs a ∧ radius xs a ≤ 1 ∧
      radius xs a * total xs ≤ a ∧
      (a:ℝ) ≤ radius xs a * (total xs + ((a:ℝ)-1)) := by
  have h := coeffs_pos hg a
  have hb := coeffs_bounds hg (a-1)
  rw [show a-1+1 = a by omega, Nat.cast_sub ha, Nat.cast_one, sub_add_cancel] at hb
  unfold radius
  refine ⟨div_pos (coeffs_pos hg _) h, (div_le_one h).mpr (coeffs_mono hg
    (Nat.sub_le _ _)), ?_, ?_⟩
  · rw [div_mul_eq_mul_div, div_le_iff₀ h]
    linarith only [hb.1]
  · rw [div_mul_eq_mul_div, le_div_iff₀ h]
    linarith only [hb.2]

theorem conditioning (hg : Good xs) (ha : 0 < a) :
    partition a (radius xs a) xs ≤
      ((((xs.length+1)*a:ℕ):ℝ)+1) * ((radius xs a)^a * coeffs xs a) := by
  have hz := (radius_spec hg ha).1
  refine (partition_le hz hg a).trans (mode_sum (coeffs_pos hg) (coeffs_lc hg)
    ha (Nat.le_mul_of_pos_left _ (Nat.succ_pos _)) _ hz ?_)
  exact div_mul_cancel₀ _ (coeffs_pos hg a).ne'

end FixedRank.SourceMode
