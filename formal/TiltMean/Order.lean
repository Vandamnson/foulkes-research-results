import TiltGain.Marks
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! Coordinate means of a monomial drawn with probability proportional to
its weight. The mean is a marked character divided by the real character.
Inserting one letter of weight one controls the mean even on a face. -/
namespace FixedRank.TiltMean
open Finset Concentration TiltGain
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ} {i j : ι}

theorem insert_unit (hx : ∀ k, 0 ≤ x k) (hj : x j = 1) (g : ℕ) :
    charSum x g ≤ charSum x (g+1) := by
  let f := Sym.cons (n := g) j
  let F (s : Sym ι (g+1)) := Concentration.mass x s.val
  have he : charSum x g = ∑ s ∈ univ.image f, F s := by
    rw [sum_image (fun u _ v _ h => (Sym.cons_inj_right j u v).mp h)]
    refine sum_congr rfl fun s _ => ?_
    change Concentration.mass x s.val = Concentration.mass x (j ::ₘ s.val)
    rw [mass_cons, hj, one_mul]
  rw [he]
  exact sum_le_sum_of_subset_of_nonneg (subset_univ _)
    (fun _ _ _ => Multiset.prod_map_nonneg (fun k _ => hx k))

theorem marked_mono (hx : ∀ k, 0 ≤ x k) (hj : x j = 1) (i : ι) (g : ℕ) :
    marked x g i ≤ marked x (g+1) i := by
  induction g with
  | zero => rw [marked_zero]; exact marked_nonneg hx _ _
  | succ g ih =>
    rw [marked_succ x (g+1), marked_succ x g]
    rw [marked_succ x g] at ih
    exact mul_le_mul_of_nonneg_left (add_le_add (insert_unit hx hj _) ih) (hx i)

theorem marked_bound (hx : ∀ k, 0 ≤ x k) (hj : x j = 1) (i : ι) (g : ℕ) :
    (1 - x i) * marked x g i ≤ x i * charSum x g := by
  have h := marked_mono hx hj i g
  rw [marked_succ] at h
  linarith only [h]

theorem radius_lower (hx : ∀ k, 0 ≤ x k) (hj : x j = 1) {g : ℕ} (hg : 0 < g)
    {δ : ℝ} (hδ : 0 < δ) (hi : x i ≤ 1)
    (hmean : δ * g * charSum x g ≤ marked x g i) :
    Real.exp (-(1 / δ)) ≤ x i ^ g := by
  have hg' : 0 < (g:ℝ) := Nat.cast_pos.mpr hg
  have hp : 0 < charSum x g := by
    have h : Monotone (charSum x) := monotone_nat_of_le_succ (insert_unit hx hj)
    have h' := h (Nat.zero_le g)
    rw [charSum_zero] at h'
    exact zero_lt_one.trans_le h'
  have hw := (mul_le_mul_of_nonneg_left hmean (sub_nonneg.mpr hi)).trans (marked_bound hx hj i g)
  rw [← mul_assoc] at hw
  have hw' := le_of_mul_le_mul_right hw hp
  have hb : 1 ≤ (1 + 1/(δ*g)) * x i := by
    rw [add_mul, one_mul, one_div, inv_mul_eq_div, ← sub_le_iff_le_add', le_div_iff₀ (by positivity)]
    exact hw'
  have he : 1 ≤ Real.exp (1/(δ*g)) * x i := by
    apply hb.trans
    rw [add_comm]
    exact mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) (hx i)
  have hpow := one_le_pow₀ he (n := g)
  rw [mul_pow, ← Real.exp_nat_mul, show (g:ℝ)*(1/(δ*g)) = 1/δ by field_simp] at hpow
  rw [Real.exp_neg, inv_le_iff_one_le_mul₀ (Real.exp_pos _)]
  rwa [mul_comm] at hpow

end
end FixedRank.TiltMean

namespace FixedRank.TiltMean
open Finset Concentration TiltGain
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {x : ι → ℝ} {i j : ι}

theorem marked_order (hx : ∀ k, 0 ≤ x k) (h : x j ≤ x i) (g : ℕ) :
    marked x g j ≤ marked x g i := by
  induction g with
  | zero => rw [marked_zero, marked_zero]
  | succ g ih =>
    rw [marked_succ, marked_succ]
    exact mul_le_mul h (add_le_add le_rfl ih) (add_nonneg (char_nonneg hx g)
      (marked_nonneg hx g j)) (hx i)

theorem marked_strict (hx : ∀ k, 0 ≤ x k) {u : ι} (hu : x u = 1)
    (h : x j < x i) {g : ℕ} (hg : 0 < g) : marked x g j < marked x g i := by
  cases g with
  | zero => omega
  | succ g =>
    have hmono : Monotone (charSum x) := monotone_nat_of_le_succ (insert_unit hx hu)
    have hp := hmono (Nat.zero_le g)
    rw [charSum_zero] at hp
    rw [marked_succ, marked_succ]
    exact (mul_lt_mul_of_pos_right h (add_pos_of_pos_of_nonneg
      (zero_lt_one.trans_le hp) (marked_nonneg hx _ j))).trans_le
      (mul_le_mul_of_nonneg_left (add_le_add le_rfl (marked_order hx h.le g)) (hx i))

theorem equal_iff (hx : ∀ k, 0 ≤ x k) {u : ι} (hu : x u = 1) {g : ℕ} (hg : 0 < g) :
    marked x g j = marked x g i ↔ x j = x i := by
  constructor
  · intro h
    exact le_antisymm (le_of_not_gt fun h' => (marked_strict hx hu h' hg).ne h.symm)
      (le_of_not_gt fun h' => (marked_strict hx hu h' hg).ne h)
  · intro h
    exact le_antisymm (marked_order hx h.le g) (marked_order hx h.ge g)

theorem marked_scale (hx : ∀ k, 0 ≤ x k) {q : ℝ} (hq : 0 ≤ q) (hq1 : q ≤ 1)
    (h : x j = q * x i) (g : ℕ) : q^g * marked x g i ≤ marked x g j := by
  induction g with
  | zero => simp [marked_zero]
  | succ g ih =>
    rw [marked_succ, marked_succ, h, pow_succ]
    calc
      _ = (q * x i) * (q^g * charSum x g + q^g * marked x g i) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (add_le_add
        (mul_le_of_le_one_left (char_nonneg hx g) (pow_le_one₀ hq hq1)) ih)
          (mul_nonneg hq (hx i))

theorem gap_control (hx : ∀ k, 0 ≤ x k) {q : ℝ} (hq : 0 ≤ q) (hq1 : q ≤ 1)
    (h : x j = q * x i) (g : ℕ) :
    marked x g i - marked x g j ≤ (1-q) * (g:ℝ)^2 * charSum x g := by
  have hqg : 1 - q^g ≤ (1-q) * g := by
    induction g with
    | zero => simp
    | succ g ih =>
      rw [pow_succ, Nat.cast_succ]
      linarith only [ih, mul_nonneg (sub_nonneg.mpr (pow_le_one₀ (n := g) hq hq1)) (sub_nonneg.mpr hq1)]
  have hi : marked x g i ≤ (g:ℝ) * charSum x g := by
    rw [← marked_sum]
    exact single_le_sum (fun k _ => marked_nonneg hx g k) (mem_univ i)
  have hs := marked_scale hx hq hq1 h g
  calc
    _ ≤ (1-q^g) * marked x g i := by linarith only [hs]
    _ ≤ ((1-q) * g) * ((g:ℝ) * charSum x g) :=
      mul_le_mul hqg hi (marked_nonneg hx g i) (mul_nonneg (sub_nonneg.mpr hq1) (Nat.cast_nonneg _))
    _ = _ := by ring

end
end FixedRank.TiltMean
