import Margin.Lines
import Mathlib.Algebra.Order.Archimedean.Real.Basic

/-! Turn a lower bound on one transverse cell into a uniform shell
margin, allowing the prescribed count to exceed the horizon slightly.
The sum on the right can be restricted to any later shell. -/
namespace FixedRank.Margin
open Finset Tilt
noncomputable section

theorem short_cost {a : ℕ} {q c : ℝ} (ha : 0 < a) (hq : 0 < q) (hq1 : q ≤ 1)
    (hc : 0 < c) (hcq : c ≤ q^a) :
    (rate q a + (1-q)) * a ≤ 1 + 1/c := by
  have h1 : rate q a * a ≤ 1 :=
    (le_div_iff₀ (Nat.cast_pos.mpr ha : (0:ℝ) < a)).mp (rate_le ha hq hq1)
  have h2 : (1-q) * a ≤ 1/c := by
    rw [le_div_iff₀ hc, mul_assoc]
    have he : br q a * (1-q) = 1-q^a := geom_sum_mul_neg q a
    have hh := (mul_le_mul_of_nonneg_left hcq (Nat.cast_nonneg a)).trans (br_lower hq hq1 a)
    rw [mul_comm]
    exact (mul_le_mul_of_nonneg_right hh (sub_nonneg.mpr hq1)).trans
      (he.trans_le (sub_le_self _ (pow_nonneg hq.le _)))
  rw [add_mul]
  exact add_le_add h1 h2

theorem uniform (c L : ℝ) (hc : 0 < c) (hL : 0 ≤ L) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ a : ℕ, N ≤ a →
    ∀ q : ℝ, 0 < q → q ≤ 1 → c ≤ q^a →
    ∀ (ι : Type) [DecidableEq ι] (S : Finset ι) (o j : ι),
      o ∈ S → j ∈ S.erase o → ∀ (u : ι → ℝ) (h : ι → ℕ),
      (∀ i ∈ S, 0 ≤ u i ∧ u i < 1) → 0 < u o → a ≤ h o → c ≤ u j →
      (∑ i ∈ S, total q (u i) (h i)) ≤ (1+κ)*a →
      (∑ i ∈ S, ((a-h i : ℕ) : ℝ)*occ (u i)) ≤ L →
      ∀ (T : Finset ι), T ⊆ S → ∀ g : ι → ℕ, (∀ i ∈ T, h i ≤ g i) →
        Real.log (u o) + κ ≤ ∑ i ∈ T, Real.log (1 - q^(g i) * u i) := by
  let κ := c/8 * c^2
  have hp : 0 < κ := by unfold κ; positivity
  obtain ⟨M,hM⟩ := exists_nat_gt ((1+1/c)*L/κ)
  refine ⟨κ,hp,M+1,?_⟩
  intro a ha q hq hq1 hqA ι _ S o j ho hj u h hu hz hh hjc hn hl T hT g hg
  have ha0 : 0 < a := by omega
  have ha' : (0:ℝ) < a := by positivity
  have hr := rate_pos ha0 hq
  have cost : (rate q a + (1-q)) * (∑ i ∈ S, ((a-h i : ℕ) : ℝ)*occ (u i)) ≤ κ := by
    have hd : (1+1/c)*L ≤ (a:ℝ)*κ :=
      (div_le_iff₀ hp).mp (hM.le.trans (Nat.cast_le.mpr (by omega)))
    refine (mul_le_mul_of_nonneg_left hl (add_nonneg hr.le (sub_nonneg.mpr hq1))).trans ?_
    apply (mul_le_mul_iff_right₀ ha').mp
    rw [← mul_assoc, mul_comm (a:ℝ)]
    exact (mul_le_mul_of_nonneg_right (short_cost ha0 hq hq1 hc hqA) hL).trans hd
  have shift : rate q a * ((∑ i ∈ S, total q (u i) (h i)) - (a:ℝ)) ≤ κ := by
    have h1 : rate q a * a ≤ 1 := (le_div_iff₀ ha').mp (rate_le ha0 hq hq1)
    have h2 : (∑ i ∈ S, total q (u i) (h i)) - (a:ℝ) ≤ (a:ℝ)*κ := by
      linarith only [hn]
    refine (mul_le_mul_of_nonneg_left h2 hr.le).trans ?_
    rw [← mul_assoc]
    exact mul_le_of_le_one_left hp.le h1
  have gain : 4*κ ≤ q^a/2 * (∑ i ∈ S.erase o, (u i)^2) := by
    have hle : c^2 ≤ ∑ i ∈ S.erase o, (u i)^2 :=
      (pow_le_pow_left₀ hc.le hjc 2).trans
        (single_le_sum (f:=fun i => (u i)^2) (fun _ _ => sq_nonneg _) hj)
    have he : 4*κ = c/2*c^2 := by unfold κ; ring
    rw [he]
    exact mul_le_mul (by linarith only [hqA]) hle (sq_nonneg _) (by positivity)
  have hmain := lines ha0 hq hq1 S o ho u h hu hz hh
  have base : Real.log (u o) + κ ≤ ∑ i ∈ S, Real.log (1 - q^(h i) * u i) := by
    linarith only [cost,shift,gain,hmain,hp]
  have hpos (i : ι) (hi : i ∈ S) : 0 < 1 - q^(h i) * u i :=
    sub_pos.mpr (lt_of_le_of_lt
      (mul_le_of_le_one_left (hu i hi).1 (pow_le_one₀ hq.le hq1)) (hu i hi).2)
  apply base.trans
  calc
    _ ≤ ∑ i ∈ T, Real.log (1 - q^(h i) * u i) :=
      sum_le_sum_of_subset_of_nonpos hT fun i hi _ =>
        Real.log_nonpos (hpos i hi).le (sub_le_self _ (mul_nonneg (pow_nonneg hq.le _) (hu i hi).1))
    _ ≤ _ := sum_le_sum fun i hi => Real.log_le_log (hpos i (hT hi))
      (sub_le_sub_left (mul_le_mul_of_nonneg_right
        (pow_le_pow_of_le_one hq.le hq1 (hg i hi)) (hu i (hT hi)).1) _)

end
end FixedRank.Margin
