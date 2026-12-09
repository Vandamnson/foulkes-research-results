import BinaryTilt.Peak
namespace FixedRank.BinaryTilt
open Tilt Finset
noncomputable section

theorem br_floor {q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) {n a : ℕ} (hn : n ≤ a) :
    (n:ℝ)*q^a ≤ br q n := by
  unfold br
  calc
    _ = ∑ _i ∈ range n, q^a := by simp
    _ ≤ _ := sum_le_sum fun i hi =>
      pow_le_pow_of_le_one hq.le hq1 ((mem_range.mp hi).le.trans hn)

theorem separation {q ε κ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (he : 0 < ε)
    (hk : 0 < κ) (hk1 : κ ≤ 1) {a d : ℕ} (ha : 0 < a) (hqa : ε ≤ q^a)
    (hd : κ*a ≤ (d:ℝ)) : ε^2*κ/(1+ε^2*κ) ≤ 1-ratio q a d := by
  have hx : κ*a ≤ ((min a d : ℕ):ℝ) := by
    rw [Nat.cast_min]
    exact le_min (mul_le_of_le_one_left (Nat.cast_nonneg _) hk1) hd
  have hmin : κ*a*ε ≤ br q d :=
    (mul_le_mul hx hqa he.le (Nat.cast_nonneg _)).trans
      ((br_floor hq hq1 (min_le_left a d)).trans (br_mono hq (min_le_right a d)))
  have hbr : br q a ≤ (a:ℝ) := by
    unfold br
    simpa using (sum_le_sum (s:=range a) (f:=fun i => q^i) (g:=fun _ => (1:ℝ))
      fun _ _ => pow_le_one₀ hq.le hq1)
  have hg : ε^2*κ*br q a ≤ q^a*br q d := by
    calc
      _ ≤ ε^2*κ*a := mul_le_mul_of_nonneg_left hbr (by positivity)
      _ = ε*(κ*a*ε) := by ring
      _ ≤ _ := mul_le_mul hqa hmin (by positivity) (pow_nonneg hq.le _)
  have hp : 0 < 1+ε^2*κ := by positivity
  have hb := br_pos hq (show 0 < a+d by omega)
  have hh : ratio q a d ≤ 1/(1+ε^2*κ) := by
    unfold ratio
    rw [div_le_div_iff₀ hb hp, br_add]
    linarith only [hg]
  have heq : ε^2*κ/(1+ε^2*κ) = 1-1/(1+ε^2*κ) := by field_simp; ring
  rw [heq]
  exact sub_le_sub_left hh _

end
end FixedRank.BinaryTilt
