import Concentration.ProfileWeight
import Matched.Separation

/-! Apply the matched Gaussian gain to each source profile. Degrees of
unoccupied fibers are unrestricted since their Gaussian factors equal one. -/
namespace FixedRank.Concentration
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

omit [DecidableEq ι] in
theorem profile_weight_gain {a D : ℕ} {q δ : ℝ} (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a)
    (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (t : ι → ℕ) (u : ι) (m : Counts (Option ι) a)
    (ht : ∀ i, 0 < (m.val (some i)).val → t i ≤ a)
    (ht' : ∀ i, 0 < (m.val (some i)).val → t i ≤ (m.val (some u)).val+1)
    (hone : t u = 1)
    (hm : δ*(a:ℝ)^2 ≤ ((m.val (some u)).val:ℝ)*(((m.val (some u)).val:ℝ)-1)) :
    Real.exp (δ*q^(4*a)*(min D a:ℕ)/6) * profileWeight (a+D) q x t m ≤
      profileWeight a q x t (pad D m) := by
  let c (i : ι) := (m.val (some i)).val
  let r (i : ι) := if c i = 0 then 1 else t i
  have hr (i : ι) : r i ≤ a := by
    by_cases hi : c i = 0
    · simp only [r, ite_eq_left hi]; omega
    · simpa only [r, ite_eq_right hi] using ht i (Nat.pos_of_ne_zero hi)
  have hr' (i : ι) : r i ≤ c u+1 := by
    by_cases hi : c i = 0
    · simp only [r, ite_eq_left hi]; omega
    · simpa only [r, ite_eq_right hi] using ht' i (Nat.pos_of_ne_zero hi)
  have hr1 : r u = 1 := by simp [r, hone]
  have same (n g : ℕ) : Matched.profile q n g c r = Matched.profile q n g c t := by
    unfold Matched.profile
    apply congrArg (Tilt.realG q (n - ∑ i, c i) g * ·)
    refine prod_congr rfl fun i _ => ?_
    by_cases hi : c i = 0
    · simp only [hi, Tilt.realG_zero_left]
    · simp only [r, ite_eq_right hi]
  have hg := Matched.matched_gain (D := D) hq hu ha c r u (tail_le m) hr hr' hr1 hm
  rw [same a (a+D), same (a+D) a] at hg
  have htS (i : ι) (hi : 0 < (m.val (some i)).val) : t i ≤ a+D :=
    (ht i hi).trans (Nat.le_add_right a D)
  have htT (i : ι) (hi : 0 < ((pad D m).val (some i)).val) : t i ≤ a :=
    ht i hi
  rw [profileWeight_eq (a+D) q x t m htS, profileWeight_eq a q x t (pad D m) htT]
  change _ * ((∏ i, x i ^ c i) * Matched.profile q a (a+D) c t) ≤
    (∏ i, x i ^ c i) * Matched.profile q (a+D) a c t
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left hg (prod_nonneg fun i _ => pow_nonneg (hx i) _)

end FixedRank.Concentration
