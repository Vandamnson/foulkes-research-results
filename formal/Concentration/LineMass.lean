import Concentration.Transfer
import Concentration.Lines
import Concentration.Mass
import Concentration.TiltLine

/-! A positive amplitude on one unit-degree line yields a uniform
fraction of the degree in tilted marked mass. The tail is bounded by
the transverse amplitude tail times a polynomial in the degree. -/
namespace FixedRank.Concentration
open Finset Tilt
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem unit_tilt_lower {a g : ℕ} {q M c v : ℝ}
    (hq : 0 < q) (hu : q ≤ 1) (ha : 1 ≤ a) (hag : a ≤ g)
    (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) (t : ι → ℕ) (u : ι)
    (hone : t u = 1) (hM : (∑ i, x i) ≤ M) (hc : 0 < c) (hxu : c ≤ x u)
    (hv : 0 < v) (hpow : v ≤ q^a) :
    (c / (2*(1+M) + 1/v)) * a ≤
      tiltAt (origin g t) (cellWeight g q x t) a * ∑ j ∈ unitSet g t u, cellWeight g q x t j := by
  let w := cellWeight g q x t
  let L := 2*(1+M) + 1/v
  have hM0 : 0 ≤ M := (sum_nonneg (s := univ) fun i _ => (hx i).1).trans hM
  have hL : 0 < L := by dsimp [L]; positivity
  have hw (j : Cells g t) : 0 ≤ w j ∧ w j ≤ 1 :=
    ⟨cellWeight_nonneg hq.le (fun i => (hx i).1) g t j,
     cellWeight_le_one hq.le hu (fun i => (hx i).2) g t j⟩
  have hs : (∑ j, w j) ≤ (1+M)*br q (g+1) := by
    calc
      _ ≤ br q (g+1) * (1+∑ i, x i) := total_weight_le g hq x (fun i => (hx i).1) t
      _ ≤ br q (g+1) * (1+M) :=
        mul_le_mul_of_nonneg_left (by linarith only [hM]) (br_pos hq (Nat.succ_pos g)).le
      _ = _ := mul_comm _ _
  have hline := marked_line_mass_of_nonneg hq hu ha hag (sum_nonneg fun i _ => (hw i).1)
    hs hc hxu hv hpow (unit_weight g q x t u hone (ha.trans hag))
  let W := tiltAt (origin g t) w a * ∑ j ∈ unitSet g t u, w j
  have h : (a : ℝ) ≤ (L/c) * W :=
    tilt_marked (origin g t) w hw (weight_origin g q x t) ha (unitSet g t u) hline
  change c / L * (a : ℝ) ≤ W
  rw [div_mul_eq_mul_div, div_le_iff₀ hL]
  calc
    c * (a : ℝ) = (a : ℝ) * c := mul_comm _ _
    _ ≤ (L / c * W) * c := mul_le_mul_of_nonneg_right h hc.le
    _ = W * L := by rw [mul_right_comm (L/c), div_mul_cancel₀ _ hc.ne', mul_comm]

omit [DecidableEq ι] in
theorem high_mass_cap {a g h : ℕ} {q tail : ℝ} (hq : 0 < q) (hu : q ≤ 1)
    (hg : g ≤ a^2) (x : ι → ℝ) (hx : ∀ i, 0 ≤ x i) (t : ι → ℕ)
    (htail : (∑ i : ι with h < t i, x i) ≤ tail) :
    (∑ j ∈ highSet g t h, cellWeight g q x t j) ≤ ((a : ℝ)^2 + 1) * tail := by
  have hb : br q (g+1) ≤ (a : ℝ)^2 + 1 := by
    calc
      _ ≤ ∑ _i ∈ range (g+1), (1 : ℝ) :=
        sum_le_sum fun _ _ => pow_le_one₀ hq.le hu
      _ = (g : ℝ) + 1 := by simp
      _ ≤ _ := by exact_mod_cast Nat.add_le_add_right hg 1
  exact (high_weight_le g hq x hx t h).trans
    (mul_le_mul hb htail (sum_nonneg fun i _ => hx i) (by positivity))

end FixedRank.Concentration
