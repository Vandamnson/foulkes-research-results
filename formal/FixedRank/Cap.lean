import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Two degree-cap errors in fixed-comparable.tex, Section 10.
The prices v are indexed by the rows after the first. The vector b
consists of the consecutive differences of the tail, and f records
the horizontal strip removed in the Pieri expansion. -/

namespace FixedRank.Cap
open Finset
variable {ι : Type*} [Fintype ι]

noncomputable def objective (P h ℓ : ℝ) (v τ b : ι → ℝ) : ℝ :=
  P - h*ℓ + ∑ i, v i * τ i + ∑ i, b i * max (h - v i) 0

noncomputable def errorExponent (P₀ h ℓ : ℝ) (v τ f : ι → ℝ) : ℝ :=
  P₀ - min h 0 * ℓ + ∑ i, v i * (τ i - f i)

theorem strip_term {u h f b : ℝ} (hf : 0 ≤ f) (hb : f ≤ b) :
    0 ≤ (u-h)*f + b*max (h-u) 0 := by
  have h1 := mul_le_mul_of_nonneg_left (le_max_left (h-u) 0) hf
  have h2 := mul_le_mul_of_nonneg_right hb (le_max_right (h-u) 0)
  linarith

theorem strip_cost {v τ b f : ι → ℝ} {h ℓ t : ℝ}
    (hf : ∀ i, 0 ≤ f i) (hb : ∀ i, f i ≤ b i)
    (hlen : ℓ ≤ ∑ i, f i) (ht : 0 ≤ t) (hv : ∀ i, t ≤ v i - max h 0) :
    t * ℓ ≤ (∑ i, v i * τ i) + (∑ i, b i * max (h - v i) 0) -
      (∑ i, v i * (τ i - f i)) - max h 0 * ℓ := by
  have hlen' := mul_le_mul_of_nonneg_left hlen (add_nonneg ht (le_max_right h 0))
  rw [mul_sum] at hlen'
  have h : (∑ i, (t + max h 0) * f i) ≤
      (∑ i, v i * τ i) + (∑ i, b i * max (h - v i) 0) -
      (∑ i, v i * (τ i - f i)) := by
    rw [← sum_add_distrib,← sum_sub_distrib]
    apply sum_le_sum
    intro i _
    have hbound := mul_le_mul_of_nonneg_right (hv i) (hf i)
    have hnn := mul_nonneg ((hf i).trans (hb i)) (le_max_right (h - v i) 0)
    linarith
  linarith only [hlen',h]

/-- Uniform saving with h allowed to have either sign.
P and P₀ are the respective log products, with h truncated to zero
in P₀ when h is positive. M is a lower bound on the integrated mean
per unit change of h. -/
theorem cap_saving {v τ b f : ι → ℝ} {P P₀ h ℓ V M : ℝ}
    (hf : ∀ i, 0 ≤ f i) (hb : ∀ i, f i ≤ b i)
    (hlen : ℓ ≤ ∑ i, f i)
    (hV : 0 ≤ V) (hv : ∀ i, V ≤ v i)
    (hM : 0 ≤ M) (hP : max h 0 * M ≤ P - P₀) :
    V / 2 * min ℓ M ≤ objective P h ℓ v τ b - errorExponent P₀ h ℓ v τ f := by
  unfold objective errorExponent
  have hid : max h 0 + min h 0 = h := by rw [max_add_min]; ring
  have hid' := congrArg (fun z : ℝ => z * ℓ) hid
  by_cases hh : max h 0 ≤ V/2
  · have hs := strip_cost (v:=v) (τ:=τ) (h:=h) hf hb hlen (show 0 ≤ V / 2 by linarith)
      (fun i => by linarith [hv i])
    have hmin := mul_le_mul_of_nonneg_left (min_le_left ℓ M) (show 0 ≤ V / 2 by linarith)
    have hnn := mul_nonneg (le_max_right h 0) hM
    linarith only [hs,hmin,hnn,hP,hid']
  · have hmin := mul_le_mul_of_nonneg_left (min_le_right ℓ M) (show 0 ≤ V / 2 by linarith)
    have hprice := mul_le_mul_of_nonneg_right (le_of_not_ge hh) hM
    have hlarge : 0 < h := by
      by_contra! hn
      rw [max_eq_right hn] at hh
      exact hh (show 0 ≤ V / 2 by linarith)
    have hrs := mul_le_mul_of_nonneg_left hlen hlarge.le
    rw [mul_sum] at hrs
    have htotal : (∑ i, h * f i) ≤ (∑ i, v i * τ i) +
        (∑ i, b i * max (h - v i) 0) - (∑ i, v i * (τ i - f i)) := by
      rw [← sum_add_distrib,← sum_sub_distrib]
      exact sum_le_sum fun i _ => by
        linarith only [strip_term (u:=v i) (h:=h) (hf i) (hb i)]
    rw [min_eq_right hlarge.le]
    linarith only [hmin,hprice,hrs,htotal,hP]



theorem exp_beats (k : ℕ) {x : ℝ} (hx : 0 ≤ x) :
    x ^ (k+1) ≤ ((k:ℝ)+1) ^ (k+1) * Real.exp x := by
  have hk : (0:ℝ) < (k:ℝ) + 1 := by positivity
  have h1 : x / ((k:ℝ)+1) ≤ Real.exp (x / ((k:ℝ)+1)) := by
    linarith [Real.add_one_le_exp (x / ((k:ℝ)+1))]
  have h2 : (x / ((k:ℝ)+1)) ^ (k+1) ≤ Real.exp x := by
    calc (x / ((k:ℝ)+1)) ^ (k+1)
        ≤ Real.exp (x / ((k:ℝ)+1)) ^ (k+1) :=
          pow_le_pow_left₀ (div_nonneg hx hk.le) h1 _
      _ = Real.exp x := by
          rw [← Real.exp_nat_mul]
          congr 1
          push_cast
          exact mul_div_cancel₀ _ hk.ne'
  have h3 : x ^ (k+1) = ((k:ℝ)+1) ^ (k+1) * (x / ((k:ℝ)+1)) ^ (k+1) := by
    rw [div_pow]
    exact (mul_div_cancel₀ _ (pow_ne_zero _ hk.ne')).symm
  rw [h3]
  exact mul_le_mul_of_nonneg_left h2 (by positivity)


/-- A uniform inequality, with z at least a constant times a^(1/3). -/
theorem exponential_saving (k : ℕ) {K A : ℝ} (hK : 0 < K) (hA : 0 < A) :
    ∃ B : ℝ, ∀ a z : ℝ, B < a → 0 ≤ a → 0 ≤ z → a ≤ K*z^3 → A*a^k < Real.exp z := by
  let C := (((3*k : ℕ) : ℝ) + 1) ^ (3*k+1)
  have hC : 0 < C := by unfold C; positivity
  let L := A*K^k*C
  have hL : 0 < L := by unfold L; positivity
  refine ⟨K * L^3,?_⟩
  intro a z ha ha₀ hz hak
  have hlz : L < z := by
    by_contra! h
    exact ha.not_ge (hak.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hz h 3) hK.le))
  have hz' := hL.trans hlz
  apply lt_of_le_of_lt (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ha₀ hak k) hA.le)
  apply lt_of_mul_lt_mul_left _ hC.le
  calc
    _ = L * z^(3*k) := by unfold L; rw [pow_mul]; ring
    _ < z*z^(3*k) := mul_lt_mul_of_pos_right hlz (pow_pos hz' _)
    _ = z^(3*k+1) := by rw [pow_succ,mul_comm]
    _ ≤ C * Real.exp z := exp_beats (3*k) hz

/-- The two truncation errors together are smaller than the uncapped
increment. The threshold is independent of F and all the error terms. -/
theorem two_errors (k : ℕ) {K A : ℝ} (hK : 0 < K) (hA : 0 < A) :
    ∃ B : ℝ, ∀ a z F L e₁ e₂ : ℝ, B < a → 0 < a → 0 ≤ z → a ≤ K*z^3 →
      Real.exp F ≤ A*a^k*L →
      e₁ ≤ A*a^k*Real.exp (F-z) → e₂ ≤ A*a^k*Real.exp (F-z) → e₁ + e₂ < L := by
  obtain ⟨B,hB⟩ := exponential_saving (k+k) hK (show 0 < 2*A^2 by positivity)
  refine ⟨B,?_⟩
  intro a z F L e₁ e₂ ha ha₀ hz hak hL h₁ h₂
  have hx := hB a z ha ha₀.le hz hak
  have hsum := add_le_add h₁ h₂
  have hmul := mul_le_mul_of_nonneg_left hsum (show 0 ≤ A*a^k by positivity)
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ A*a^k by positivity)
  refine lt_of_lt_of_le ?_ hL
  refine lt_of_le_of_lt hmul ?_
  calc
    _ = 2*A^2*a^(k+k)*Real.exp (F-z) := by rw [pow_add]; ring
    _ < Real.exp z * Real.exp (F-z) := mul_lt_mul_of_pos_right hx (Real.exp_pos _)
    _ = Real.exp F := by rw [← Real.exp_add]; congr 1; ring

end FixedRank.Cap
