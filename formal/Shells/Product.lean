import Margin.Ternary
import Extraction.Perturb

/-! The geometric factors added on one diagonal of the triangular
alphabet. The count shift is included once per diagonal. -/
namespace FixedRank.Shells
open Finset Extraction Margin
noncomputable section

def radius (z q t : ℝ) (r j : ℕ) := q^(r-j) * (z*t^j)

def scalar (z q t : ℝ) (r : ℕ) :=
  z / ∏ j ∈ range (r+1), (1 - radius z q t r j)

def diagonal (z q t : ℝ) (r : ℕ) (w : ℂ) (u : ℕ → ℂ) : ℂ :=
  (z:ℂ)*w / ∏ j ∈ range (r+1), (1 - (radius z q t r j:ℂ)*u j)

theorem radius_bounds {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 ≤ t) (ht1 : t ≤ 1) (r j : ℕ) :
    0 ≤ radius z q t r j ∧ radius z q t r j < 1 := by
  have hu := mul_nonneg hz.le (pow_nonneg ht j)
  exact ⟨mul_nonneg (pow_nonneg hq.le _) hu,
    (mul_le_of_le_one_left hu (pow_le_one₀ hq.le hq1)).trans_lt
      ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht ht1)).trans_lt hz1)⟩

theorem diagonal_le {z q t : ℝ} {r : ℕ} {w : ℂ} {u : ℕ → ℂ}
    (hz : 0 < z) (hp : ∀ j, 0 ≤ radius z q t r j ∧ radius z q t r j < 1)
    (hw : ‖w‖ ≤ 1) (hu : ∀ j, ‖u j‖ ≤ 1) :
    ‖diagonal z q t r w u‖ ≤ scalar z q t r := by
  rw [diagonal, scalar, norm_div, norm_mul, Complex.norm_of_nonneg hz.le, norm_prod]
  refine div_le_div₀ hz.le (mul_le_of_le_one_right hz.le hw)
    (prod_pos fun j _ => sub_pos.mpr (hp j).2) ?_
  apply prod_le_prod₀ (fun j _ => sub_nonneg.mpr (hp j).2.le)
  intro j _
  refine le_trans ?_ (norm_sub_norm_le (1 : ℂ) ((radius z q t r j:ℂ)*u j))
  rw [norm_one,norm_mul,Complex.norm_of_nonneg (hp j).1]
  exact sub_le_sub_left (mul_le_of_le_one_right (hp j).1 (hu j)) _

theorem scalar_le {z q t κ : ℝ} {r : ℕ} (hz : 0 < z)
    (hp : ∀ j, radius z q t r j < 1)
    (h : Real.log z + κ ≤ ∑ j ∈ range (r+1), Real.log (1 - radius z q t r j)) :
    scalar z q t r ≤ Real.exp (-κ) := by
  have hd : 0 < ∏ j ∈ range (r+1), (1 - radius z q t r j) :=
    prod_pos fun j _ => sub_pos.mpr (hp j)
  rw [scalar, ← Real.log_le_log_iff (div_pos hz hd) (Real.exp_pos _), Real.log_div hz.ne' hd.ne',
    Real.log_prod (fun j _ => (sub_pos.mpr (hp j)).ne'), Real.log_exp]
  linarith only [h]

end
end FixedRank.Shells
