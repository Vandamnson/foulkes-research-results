import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Scalar estimates for §6 of short-row-expansion.tex.

The parameter C is a natural polynomial exponent. The lower bound on the
shift of partition degrees and the logarithmic partition estimates are
explicit inputs. All layer bounds are uniform in the finite index set.
-/
namespace FixedRank
open Filter Finset
open scoped Topology
noncomputable section

/-- The square-root separation that supplies exponential decay. -/
theorem thin_root_gap {n n' r a : ℝ} {m : ℕ}
    (hn : 0 ≤ n) (hnn' : n ≤ n') (hnr : n' ≤ r) (hr : 0 < r)
    (hshift : ((m - 1 : ℕ) : ℝ) * a / 2 ≤ n' - n) :
    ((m - 1 : ℕ) : ℝ) * a / (4 * Real.sqrt r) ≤ Real.sqrt n' - Real.sqrt n := by
  have hpos := Real.sqrt_pos.mpr hr
  apply (div_le_iff₀ (by positivity : 0 < 4 * Real.sqrt r)).mpr
  have h := mul_le_mul_of_nonneg_left
    (add_le_add (Real.sqrt_le_sqrt hnr) (Real.sqrt_le_sqrt (hnn'.trans hnr)))
    (sub_nonneg.mpr (Real.sqrt_le_sqrt hnn'))
  linarith only [h, hshift, Real.sq_sqrt hn, Real.sq_sqrt (hn.trans hnn')]


/-- Transfer an upper and a lower Hardy–Ramanujan type logarithmic
estimate to an exponential saving for the ratio of the two counts.
Take n,n' to be the scalar partition degrees and x,y their counts. -/
theorem thin_count_ratio {n n' r a κ x y : ℝ} {m P : ℕ}
    (ha : 2 ≤ a) (hκ : 0 < κ) (hx : 0 < x) (hy : 0 < y)
    (hn : 0 ≤ n) (hnn' : n ≤ n') (hnr : n' ≤ r) (hr : 0 < r) (hra : r ≤ a^2)
    (hshift : ((m - 1 : ℕ) : ℝ) * a / 2 ≤ n' - n)
    (hupper : Real.log x ≤ κ * Real.sqrt n + P * Real.log (n+2))
    (hlower : κ * Real.sqrt n' - P * Real.log (n'+2) ≤ Real.log y) :
    x/y ≤ a^(6*P) * Real.exp (-((m - 1 : ℕ) : ℝ) * (κ/4 * a / Real.sqrt r)) := by
  have ha₀ : 0 < a := by linarith
  have hsmall (t : ℝ) (ht : 0 ≤ t) (htr : t ≤ r) :
      Real.log (t+2) ≤ 3 * Real.log a := by
    have h : t + 2 ≤ a ^ 3 := by
      have hs : 2 ≤ a^2 := by nlinarith
      linarith only [htr,hra,hs,mul_le_mul_of_nonneg_right ha (sq_nonneg a)]
    have hh := Real.log_le_log (show 0 < t+2 by linarith) h
    rw [Real.log_pow] at hh
    norm_num at hh
    exact hh
  have h₁ := mul_le_mul_of_nonneg_left (hsmall n hn (hnn'.trans hnr)) (Nat.cast_nonneg P)
  have h₂ := mul_le_mul_of_nonneg_left (hsmall n' (hn.trans hnn') hnr) (Nat.cast_nonneg P)
  have h₃ := mul_le_mul_of_nonneg_left (thin_root_gap hn hnn' hnr hr hshift) hκ.le
  apply (Real.log_le_log_iff (div_pos hx hy) (mul_pos (pow_pos ha₀ _) (Real.exp_pos _))).mp
  rw [Real.log_div hx.ne' hy.ne',Real.log_mul (pow_pos ha₀ _).ne' (Real.exp_pos _).ne',
    Real.log_exp,Real.log_pow]
  push_cast
  rw [show -((m - 1 : ℕ) : ℝ) * (κ/4 * a / Real.sqrt r) =
      -(κ * (((m - 1 : ℕ) : ℝ) * a / (4 * Real.sqrt r))) by
        rw [div_mul_eq_mul_div,div_div]; ring]
  linarith only [hupper,hlower,h₁,h₂,h₃]

/-- Real majorant of a discarded layer. -/
def thinLayer (a r c : ℝ) (C m : ℕ) : ℝ :=
  a ^ (C * m) * Real.exp (-((m - 1 : ℕ) : ℝ) * (c * a / Real.sqrt r))

private theorem thin_layer_point {a r c : ℝ} {C m : ℕ}
    (ha : 2 ≤ a) (hm : 2 ≤ m)
    (hsep : (2 * (C : ℝ) + 1) * Real.log a ≤ c * a / Real.sqrt r) :
    thinLayer a r c C m ≤ a⁻¹ * ((1 : ℝ) / 2) ^ (m - 2) := by
  have ha₀ : 0 < a := by linarith
  have hlog := Real.log_le_log (by norm_num : (0:ℝ) < 2) ha
  have hlog₀ := Real.log_nonneg (show 1 ≤ a by linarith)
  obtain ⟨j,rfl⟩ : ∃ j, m = j+2 := ⟨m-2,by omega⟩
  have h₁ := mul_le_mul_of_nonneg_left hsep (show 0 ≤ (j:ℝ)+1 by positivity)
  have h₂ := mul_le_mul_of_nonneg_left hlog (Nat.cast_nonneg j)
  have h₃ := mul_nonneg (mul_nonneg (Nat.cast_nonneg j) (Nat.cast_nonneg C)) hlog₀
  unfold thinLayer
  rw [← Real.exp_log (pow_pos ha₀ (C * (j+2))), Real.log_pow, ← Real.exp_add]
  have hneg : a⁻¹ = Real.exp (-Real.log a) := by rw [Real.exp_neg,Real.exp_log ha₀]
  have hhalf : (1:ℝ) / 2 = Real.exp (-Real.log 2) := by
    rw [Real.exp_neg, Real.exp_log (by norm_num : (0:ℝ) < 2),one_div]
  rw [hneg,hhalf, ← Real.exp_nat_mul, ← Real.exp_add, Real.exp_le_exp]
  rw [show j+2-1 = j+1 by omega,show j+2-2 = j by omega]
  push_cast
  linarith only [h₁,h₂,h₃]

/-- A single explicit cutoff works for every finite set of discarded layers. -/
theorem thin_layer_sum {a r c : ℝ} {C : ℕ} (ha : 2 ≤ a)
    (hsep : (2 * (C : ℝ) + 1) * Real.log a ≤ c * a / Real.sqrt r)
    (S : Finset ℕ) (hS : ∀ m ∈ S, 2 ≤ m) :
    (∑ m ∈ S, thinLayer a r c C m) ≤ 2 / a := by
  have ha₀ : 0 < a := by linarith
  have inj : Set.InjOn (fun m : ℕ => m-2) S := by
    intro m hm n hn he
    have := hS m hm
    have := hS n hn
    dsimp only at he
    omega
  have hgeom : (∑ m ∈ S, ((1:ℝ)/2) ^ (m-2)) ≤ 2 := by
    have h := sum_le_hasSum (S.image (fun m : ℕ => m-2))
      (fun m _ => by positivity) hasSum_geometric_two
    rw [Finset.sum_image inj] at h
    exact h
  calc
    _ ≤ ∑ m ∈ S, a⁻¹ * ((1:ℝ)/2) ^ (m-2) :=
      sum_le_sum (fun m hm => thin_layer_point ha (hS m hm) hsep)
    _ = a⁻¹ * (∑ m ∈ S, ((1:ℝ)/2) ^ (m-2)) := (Finset.mul_sum _ _ _).symm
    _ ≤ a⁻¹ * 2 := mul_le_mul_of_nonneg_left hgeom (inv_nonneg.mpr ha₀.le)
    _ = _ := by rw [div_eq_mul_inv,mul_comm]

/-- The small-row hypothesis gives a uniform little-oh estimate, including
when the number of discarded layers varies with the parameters. -/
theorem thin_layers_vanish {a r : ℕ → ℝ} {c : ℝ} (C : ℕ)
    (ha : Tendsto a atTop atTop) (hr : ∀ᶠ n in atTop, 0 < r n) (hc : 0 < c)
    (hs : Tendsto (fun n => Real.sqrt (r n) * Real.log (a n + 2) / a n) atTop (𝓝 0))
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n in atTop, ∀ S : Finset ℕ, (∀ m ∈ S, 2 ≤ m) →
      (∑ m ∈ S, thinLayer (a n) (r n) c C m) < ε := by
  let K := 2 * (C : ℝ) + 1
  have hK : 0 < K := by unfold K; positivity
  filter_upwards [ha.eventually (eventually_ge_atTop 2),hr,
    ha.eventually (eventually_gt_atTop (2/ε)), hs.eventually (gt_mem_nhds (div_pos hc hK))]
    with n han hrn hεn hsn
  have ha₀ : 0 < a n := by linarith
  have hroot := Real.sqrt_pos.mpr hrn
  have hlog := Real.log_le_log ha₀ (show a n ≤ a n + 2 by linarith)
  have hsmall : Real.sqrt (r n) * Real.log (a n + 2) < c / K * a n :=
    (div_lt_iff₀ ha₀).mp hsn
  rw [div_mul_eq_mul_div] at hsmall
  have hsep : K * Real.log (a n) ≤ c * a n / Real.sqrt (r n) := by
    apply (le_div_iff₀ hroot).mpr
    have hh := mul_le_mul_of_nonneg_left hlog (mul_pos hK hroot).le
    linarith only [hh,(lt_div_iff₀ hK).mp hsmall]
  intro S hS
  apply lt_of_le_of_lt (thin_layer_sum (C:=C) han hsep S hS)
  exact (div_lt_iff₀ ha₀).mpr (by linarith only [(div_lt_iff₀ hε).mp hεn])

/-- A nonnegative leading layer dominates signed discarded layers, with no
division by the leading layer and exact equality when it vanishes. -/
theorem thin_layers_sign {a r : ℕ → ℝ} {c : ℝ} (C : ℕ)
    (ha : Tendsto a atTop atTop) (hr : ∀ᶠ n in atTop, 0 < r n) (hc : 0 < c)
    (hs : Tendsto (fun n => Real.sqrt (r n) * Real.log (a n + 2) / a n) atTop (𝓝 0)) :
    ∀ᶠ n in atTop, ∀ (S : Finset ℕ) (L : ℝ) (error : ℕ → ℝ),
      (∀ m ∈ S, 2 ≤ m) → 0 ≤ L →
      (∀ m ∈ S, |error m| ≤ L * thinLayer (a n) (r n) c C m) →
      L / 2 ≤ L + ∑ m ∈ S, error m ∧ (L = 0 → ∑ m ∈ S, error m = 0) := by
  filter_upwards [thin_layers_vanish C ha hr hc hs (by norm_num : (0:ℝ) < 1/2)] with n hn
  intro S L error hS hL he
  have h := (Finset.abs_sum_le_sum_abs error S).trans (Finset.sum_le_sum he)
  rw [← Finset.mul_sum] at h
  obtain ⟨hl,hu⟩ := abs_le.mp (h.trans (mul_le_mul_of_nonneg_left (hn S hS).le hL))
  constructor
  · linarith
  · intro hz
    linarith

end
end FixedRank
