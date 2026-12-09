import Tilt.Scale

/-! Compare the full scalar mass with one marked geometric line
when its amplitude and its geometric endpoint are bounded below. -/
namespace FixedRank.Concentration
open Tilt Finset

theorem br_power_le {q : ℝ} (hq : 0 < q) (hu : q ≤ 1) {a g : ℕ} (hag : a ≤ g) :
    (a:ℝ) * q^a ≤ br q g :=
  (br_lower hq hu a).trans (br_mono hq hag)

theorem br_succ_le_double {q : ℝ} (hq : 0 < q) (hu : q ≤ 1) {g : ℕ} (hg : 0 < g) :
    br q (g+1) ≤ 2*br q g := by
  have h1 : 1 ≤ br q g := by
    calc
      (1:ℝ) = br q 1 := by simp [br]
      _ ≤ br q g := br_mono hq hg
  have hp : q^g ≤ 1 := pow_le_one₀ hq.le hu
  have he : br q (g+1) = br q g + q^g := by
    unfold br
    rw [sum_range_succ]
  linarith only [h1, hp, he]

theorem marked_line_mass {q s M c v x uWeight : ℝ} {a g : ℕ}
    (hq : 0 < q) (hu : q ≤ 1) (ha : 1 ≤ a) (hag : a ≤ g)
    (hM : 0 ≤ 1+M) (hs : s ≤ (1+M)*br q (g+1))
    (hc : 0 < c) (hx : c ≤ x) (hv : 0 < v) (hpow : v ≤ q^a)
    (hweight : uWeight = x*br q g) :
    s + (a:ℝ) - 1 ≤ ((2*(1+M)+1/v)/c) * uWeight := by
  have hg : 0 < g := ha.trans hag
  have hr : 0 ≤ br q g := (br_pos hq hg).le
  have hs' := hs.trans (mul_le_mul_of_nonneg_left (br_succ_le_double hq hu hg) hM)
  have ha' : (a:ℝ) ≤ (1/v)*br q g := by
    rw [div_mul_eq_mul_div, one_mul]
    exact (le_div_iff₀ hv).mpr ((mul_le_mul_of_nonneg_left hpow (Nat.cast_nonneg a)).trans
      (br_power_le hq hu hag))
  let L := 2*(1+M)+1/v
  have hL : 0 ≤ L := add_nonneg (mul_nonneg zero_le_two hM) (one_div_pos.mpr hv).le
  calc
    _ ≤ L * br q g := by
      unfold L
      linarith only [hs', ha']
    _ = (L/c) * (c * br q g) := by rw [← mul_assoc, div_mul_cancel₀ _ hc.ne']
    _ ≤ (L/c) * (x * br q g) := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right hx hr) (div_nonneg hL hc.le)
    _ = _ := by rw [hweight]

theorem marked_line_mass_of_nonneg {q s M c v x uWeight : ℝ} {a g : ℕ}
    (hq : 0 < q) (hu : q ≤ 1) (ha : 1 ≤ a) (hag : a ≤ g)
    (hs0 : 0 ≤ s) (hs : s ≤ (1+M)*br q (g+1))
    (hc : 0 < c) (hx : c ≤ x) (hv : 0 < v) (hpow : v ≤ q^a)
    (hweight : uWeight = x*br q g) :
    s + (a:ℝ) - 1 ≤ ((2*(1+M)+1/v)/c) * uWeight := by
  have hp := br_pos hq (Nat.succ_pos g)
  have hM : 0 ≤ 1+M := by
    by_contra! h
    exact (not_lt_of_ge (hs0.trans hs)) (mul_neg_of_neg_of_pos h hp)
  exact marked_line_mass hq hu ha hag hM hs hc hx hv hpow hweight

end FixedRank.Concentration
