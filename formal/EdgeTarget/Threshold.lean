import Concentration.Error
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.FieldSimp

namespace FixedRank.EdgeTarget
open Filter Real
noncomputable section

theorem threshold {c B : ℝ} (hc : 0 < c) (hB : 0 < B) (k : ℕ) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → Real.exp (-c*a) * (a:ℝ)^k ≤ B := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 ((Concentration.polynomial_exp_zero k hc).eventually
    (gt_mem_nhds hB))
  refine ⟨N,fun a ha => ?_⟩
  rw [mul_comm]
  exact (mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (Nat.cast_nonneg a)
    (le_add_of_nonneg_right zero_le_one) k) (Real.exp_pos _).le).trans (hN a ha).le

theorem grouped_scalar {B X L V R : ℝ} {G Z : ℂ} (hb : 0 < B) (hx : 0 < X)
    (hl : 1 ≤ L) (hv : 1 ≤ V) (hr : R*X ≤ B/2) (hg : B*L*V/X ≤ G.re)
    (hz : ‖Z-G‖ ≤ B/2*L*V/X) : R ≤ Z.re := by
  have hh := (abs_le.mp ((Complex.abs_re_le_norm _).trans hz)).1
  rw [Complex.sub_re] at hh
  have hl0 : 0 ≤ L := zero_le_one.trans hl
  have h1 := (le_div_iff₀ hx).mpr (hr.trans (show B/2 ≤ B/2*L*V from
    (le_mul_of_one_le_right (by positivity) hl).trans
      (le_mul_of_one_le_right (by positivity) hv)))
  rw [show B*L*V/X=2*(B/2*L*V/X) by ring] at hg
  linarith only [hh,h1,hg]

theorem ordinary_scalar {B A r β W T V R : ℝ} {G Z : ℂ}
    (hb : 0 < B) (ha : 0 < A) (hr : 0 ≤ r) (hβ : 0 < β)
    (hw : r*β ≤ W) (hg : B ≤ G.re*A) (hv : 0 < V) (ht : T ≤ V*r)
    (he : R*(A*V) ≤ β*B/2*T)
    (hz : ‖Z-(W:ℂ)*G‖ ≤ β*B/2*r/A) : R ≤ Z.re := by
  have hh := (abs_le.mp ((Complex.abs_re_le_norm _).trans hz)).1
  simp only [Complex.sub_re, Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,
    zero_mul,sub_zero] at hh
  have hgm : r*β*B ≤ W*(G.re*A) :=
    mul_le_mul hw hg hb.le ((mul_nonneg hr hβ.le).trans hw)
  have h1 : R*A ≤ β*B/2*r := by
    apply (mul_le_mul_iff_left₀ hv).mp
    linarith only [he,mul_le_mul_of_nonneg_left ht (show 0 ≤ β*B/2 by positivity)]
  have h2 : -(β*B/2*r) ≤ (Z.re-W*G.re)*A := by
    rw [← div_le_iff₀ ha, neg_div]
    exact hh
  apply (mul_le_mul_iff_left₀ ha).mp
  linarith only [hgm,h1,h2]

end
end FixedRank.EdgeTarget
