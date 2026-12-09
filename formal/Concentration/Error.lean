import Concentration.Retain
import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import Mathlib.Tactic.Linarith

/-! Quantitative bounds on the two discarded masses. A polynomial
alphabet size and linearly growing marked mass suffice for uniform
decay. The estimates allow the alphabet to vary with the degree. -/
namespace FixedRank.Concentration
open Filter Real
open scoped Topology

theorem polynomial_exp_zero (d : ℕ) {c : ℝ} (hc : 0 < c) :
    Tendsto (fun a : ℕ => ((a : ℝ) + 1)^d * exp (-c * a)) atTop (𝓝 0) := by
  have ht : Tendsto (fun a : ℕ => (a : ℝ) + 1) atTop atTop :=
    tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
  have h := ((tendsto_rpow_mul_exp_neg_mul_atTop_nhds_zero (d : ℝ) c hc).comp ht).mul_const (exp c)
  rw [zero_mul] at h
  refine h.congr' ?_
  filter_upwards with a
  change (((a : ℝ) + 1)^(d : ℝ) * exp (-c * ((a : ℝ) + 1))) * exp c =
    ((a : ℝ) + 1)^d * exp (-c * a)
  rw [Real.rpow_natCast, mul_assoc, ← Real.exp_add,
    show -c * ((a : ℝ) + 1) + c = -c * a by ring]

theorem lowError_decay {a d n h : ℕ} {ε z S : ℝ} (hn : n ≤ (a+1)^d)
    (hS : ε * a ≤ z * S) (hh : (h : ℝ) ≤ ε * a / 16) :
    lowError z S n a h ≤ ((a : ℝ) + 1)^(d+1) * exp (-(3*ε/16) * a) := by
  have hk : n*a + 1 ≤ (a+1)^(d+1) := by
    calc
      n*a + 1 ≤ (a+1)^d*a + (a+1)^d :=
        Nat.add_le_add (Nat.mul_le_mul_right a hn) (Nat.one_le_pow d _ (Nat.succ_pos a))
      _ = (a+1)^(d+1) := by rw [pow_succ, Nat.mul_succ]
  have hp : ((n*a : ℕ) : ℝ) + 1 ≤ ((a : ℝ) + 1)^(d+1) := by exact_mod_cast hk
  have htwo : (2 : ℝ)^h ≤ exp (h : ℝ) := by
    calc
      _ ≤ (exp 1)^h := pow_le_pow_left₀ (by norm_num) (by linarith only [add_one_le_exp (1 : ℝ)]) _
      _ = exp (h : ℝ) := by rw [← Real.exp_nat_mul, mul_one]
  have hfactor : (2 : ℝ)^h * exp (-(z*S)/4) ≤ exp (-(3*ε/16) * a) := by
    calc
      _ ≤ exp (h : ℝ) * exp (-(z*S)/4) :=
        mul_le_mul_of_nonneg_right htwo (exp_pos _).le
      _ = exp ((h : ℝ) + (-(z*S)/4)) := (Real.exp_add _ _).symm
      _ ≤ _ := Real.exp_le_exp.mpr (by linarith only [hh, hS])
  unfold lowError
  rw [mul_right_comm ((2 : ℝ)^h)]
  exact mul_le_mul hfactor hp (by positivity) (exp_pos _).le |>.trans_eq (mul_comm _ _)

theorem highError_decay {a d : ℕ} {c z H : ℝ} (hz : z ≤ 1) (hH : 0 ≤ H)
    (hbound : H ≤ ((a : ℝ) + 1)^d * exp (-c * a)) :
    H * z ≤ ((a : ℝ) + 1)^d * exp (-c * a) :=
  (mul_le_of_le_one_right hH hz).trans hbound

theorem lowError_tendsto (d : ℕ) {ε : ℝ} (hε : 0 < ε) (n h : ℕ → ℕ) (z S : ℕ → ℝ)
    (hbound : ∀ᶠ a : ℕ in atTop, n a ≤ (a+1)^d ∧
      ε * a ≤ z a * S a ∧ (h a : ℝ) ≤ ε * a / 16) :
    Tendsto (fun a => lowError (z a) (S a) (n a) a (h a)) atTop (𝓝 0) := by
  refine squeeze_zero' (Eventually.of_forall fun a => ?_) ?_
    (polynomial_exp_zero (d+1) (show 0 < 3*ε/16 by positivity))
  · unfold lowError
    positivity
  · filter_upwards [hbound] with a hA
    exact lowError_decay hA.1 hA.2.1 hA.2.2

theorem highError_tendsto (d : ℕ) {c : ℝ} (hc : 0 < c) (z H : ℕ → ℝ)
    (hbound : ∀ᶠ a : ℕ in atTop, 0 ≤ z a ∧ z a ≤ 1 ∧ 0 ≤ H a ∧
      H a ≤ ((a : ℝ) + 1)^d * exp (-c * a)) :
    Tendsto (fun a => H a * z a) atTop (𝓝 0) := by
  refine squeeze_zero' ?_ ?_ (polynomial_exp_zero d hc)
  · filter_upwards [hbound] with a hA
    exact mul_nonneg hA.2.2.1 hA.1
  · filter_upwards [hbound] with a hA
    exact highError_decay hA.2.1 hA.2.2.1 hA.2.2.2

theorem errors_eventually (d : ℕ) {ε c η : ℝ} (hε : 0 < ε) (hc : 0 < c) (hη : 0 < η) :
    ∀ᶠ a : ℕ in atTop, ∀ n h : ℕ, ∀ z S H : ℝ, n ≤ (a+1)^d →
      ε * a ≤ z * S → (h : ℝ) ≤ ε * a / 16 → z ≤ 1 → 0 ≤ H →
      H ≤ ((a : ℝ) + 1)^d * exp (-c * a) →
      lowError z S n a h + H*z < η := by
  have hhalf : 0 < η/2 := by linarith
  have hlow := (polynomial_exp_zero (d+1) (show 0 < 3*ε/16 by positivity)).eventually
    (gt_mem_nhds hhalf)
  have hhigh := (polynomial_exp_zero d hc).eventually (gt_mem_nhds hhalf)
  filter_upwards [hlow, hhigh] with a hA hB
  intro n h z S H hn hS hh hz hH hbound
  have A := (lowError_decay hn hS hh).trans_lt hA
  have B := (highError_decay hz hH hbound).trans_lt hB
  linarith

end FixedRank.Concentration
