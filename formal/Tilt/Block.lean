import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Cosine pair and block estimates used for Fourier decay bounds. -/

namespace FixedRank.Tilt

open Finset

/-- A pair estimate for cosine defects: the defect at `y` is controlled by the defects at
`x` and `x + y`. -/
theorem pair_cost (x y : ℝ) :
    1 - Real.cos y ≤ 2 * ((1 - Real.cos x) + (1 - Real.cos (x + y))) := by
  have hcos : Real.cos y =
      Real.cos (x + y) * Real.cos x + Real.sin (x + y) * Real.sin x := by
    have e : y = (x + y) - x := by ring
    calc Real.cos y = Real.cos ((x + y) - x) := by rw [← e]
      _ = Real.cos (x + y) * Real.cos x + Real.sin (x + y) * Real.sin x :=
        Real.cos_sub _ _
  rw [hcos]
  nlinarith [sq_nonneg (Real.cos x + Real.cos (x + y) - 2),
    sq_nonneg (Real.sin x + Real.sin (x + y)),
    Real.sin_sq_add_cos_sq x, Real.sin_sq_add_cos_sq (x + y)]

/-- Block estimate: over a block of length `L ≥ 2h`, the total cosine defect along an
arithmetic progression controls the defect at the step `h * φ`. -/
theorem block_cost {L h : ℕ} (hh : 2 * h ≤ L) (x φ : ℝ) :
    (L : ℝ) * (1 - Real.cos ((h : ℝ) * φ)) ≤
      8 * ∑ i ∈ range L, (1 - Real.cos (x + (i : ℝ) * φ)) := by
  have hnn : ∀ i : ℕ, 0 ≤ 1 - Real.cos (x + (i : ℝ) * φ) := fun i => by
    linarith [Real.cos_le_one (x + (i : ℝ) * φ)]
  have hc : 0 ≤ 1 - Real.cos ((h : ℝ) * φ) := by
    linarith [Real.cos_le_one ((h : ℝ) * φ)]
  obtain ⟨m, rfl⟩ : ∃ m, L = h + m := ⟨L - h, by omega⟩
  have hm : h ≤ m := by omega
  have hm' : (h : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
  have hprod : (h : ℝ) * (1 - Real.cos ((h : ℝ) * φ)) ≤
      (m : ℝ) * (1 - Real.cos ((h : ℝ) * φ)) :=
    mul_le_mul_of_nonneg_right hm' hc
  have hsplit : ∑ i ∈ range (h + m), (1 - Real.cos (x + (i : ℝ) * φ)) =
      ∑ i ∈ range h, (1 - Real.cos (x + (i : ℝ) * φ)) +
        ∑ i ∈ range m, (1 - Real.cos (x + ((h + i : ℕ) : ℝ) * φ)) :=
    Finset.sum_range_add (fun i : ℕ => 1 - Real.cos (x + (i : ℝ) * φ)) h m
  have hsplit2 : ∑ i ∈ range (h + m), (1 - Real.cos (x + (i : ℝ) * φ)) =
      ∑ i ∈ range m, (1 - Real.cos (x + (i : ℝ) * φ)) +
        ∑ i ∈ range h, (1 - Real.cos (x + ((m + i : ℕ) : ℝ) * φ)) := by
    rw [Nat.add_comm h m]
    exact Finset.sum_range_add (fun i : ℕ => 1 - Real.cos (x + (i : ℝ) * φ)) m h
  have h1 : 0 ≤ ∑ i ∈ range h, (1 - Real.cos (x + (i : ℝ) * φ)) :=
    Finset.sum_nonneg fun i _ => hnn i
  have h2 : 0 ≤ ∑ i ∈ range h, (1 - Real.cos (x + ((m + i : ℕ) : ℝ) * φ)) :=
    Finset.sum_nonneg fun i _ => hnn (m + i)
  have hpair : ∑ _i ∈ range m, (1 - Real.cos ((h : ℝ) * φ)) ≤
      ∑ i ∈ range m, 2 * ((1 - Real.cos (x + (i : ℝ) * φ)) +
        (1 - Real.cos (x + ((h + i : ℕ) : ℝ) * φ))) := by
    apply Finset.sum_le_sum
    intro i _
    have e : x + ((h + i : ℕ) : ℝ) * φ = (x + (i : ℝ) * φ) + (h : ℝ) * φ := by
      push_cast
      ring
    rw [e]
    exact pair_cost _ _
  have hconst : ∑ _i ∈ range m, (1 - Real.cos ((h : ℝ) * φ)) =
      (m : ℝ) * (1 - Real.cos ((h : ℝ) * φ)) := by
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hdist : ∑ i ∈ range m, 2 * ((1 - Real.cos (x + (i : ℝ) * φ)) +
        (1 - Real.cos (x + ((h + i : ℕ) : ℝ) * φ))) =
      2 * (∑ i ∈ range m, (1 - Real.cos (x + (i : ℝ) * φ)) +
        ∑ i ∈ range m, (1 - Real.cos (x + ((h + i : ℕ) : ℝ) * φ))) := by
    rw [← Finset.mul_sum, Finset.sum_add_distrib]
  rw [hconst, hdist] at hpair
  rw [Nat.cast_add]
  linarith [hprod, hpair, hsplit, hsplit2, h1, h2]

end FixedRank.Tilt
