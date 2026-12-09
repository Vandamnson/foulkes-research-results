import Shells.Common
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds

namespace FixedRank.EdgeEnergy

open Finset

/-- Closed form of the quadratic power sum. -/
lemma sum_sq_closed (x y : ℝ) (n : ℕ) :
    ∑ i ∈ range n, (x + (i:ℝ)*y)^2
      = (n:ℝ)*x^2 + (n:ℝ)*((n:ℝ)-1)*x*y
        + y^2*((n:ℝ)*((n:ℝ)-1)*(2*(n:ℝ)-1))/6 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, ih]
    push_cast
    ring

theorem energy_lower (n : ℕ) (hn : 2 ≤ n) (x y : ℝ) :
    (n:ℝ)/100 * (x^2 + ((n:ℝ)*y)^2) ≤ ∑ i ∈ range n, (x+(i:ℝ)*y)^2 := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have hm1 : 1 ≤ m := by omega
  have hm : (1:ℝ) ≤ (m:ℝ) := by exact_mod_cast hm1
  have h0 : (0:ℝ) ≤ (m:ℝ) + 1 := by linarith
  have key : 0 ≤ 100*(x^2 + (m:ℝ)*x*y + y^2*((m:ℝ)*(2*(m:ℝ)+1))/6)
      - x^2 - ((m:ℝ)+1)^2*y^2 := by
    nlinarith [sq_nonneg (x + (m:ℝ)*y/2 + (m:ℝ)*y/198), sq_nonneg ((m:ℝ)*y),
      mul_nonneg (sub_nonneg.2 hm) (sq_nonneg y), sq_nonneg y]
  rw [sum_sq_closed]
  push_cast
  nlinarith [mul_nonneg h0 key]

theorem energy_lower_pair (n : ℕ) (hn : 2 ≤ n) (x y z : ℝ) :
    (n:ℝ)/500 * (x^2 + ((n:ℝ)*y)^2 + z^2)
      ≤ ∑ i ∈ range n, ((x+(i:ℝ)*y)^2 + (x+(i:ℝ)*y+z)^2) := by
  rw [sum_add_distrib]
  have h1 := energy_lower n hn x y
  have h2 := energy_lower n hn (x + z) y
  have hs : ∑ i ∈ range n, (x + (i:ℝ)*y + z)^2
      = ∑ i ∈ range n, (x + z + (i:ℝ)*y)^2 :=
    sum_congr rfl (fun i _ => by ring)
  rw [hs]
  have hn0 : (0:ℝ) ≤ (n:ℝ) := Nat.cast_nonneg n
  have hq : 0 ≤ 9*x^2 + 10*x*z + 4*z^2 := by
    nlinarith [sq_nonneg (3*x + 5/3*z), sq_nonneg z]
  nlinarith [mul_nonneg hn0 hq, mul_nonneg hn0 (sq_nonneg ((n:ℝ)*y))]

end FixedRank.EdgeEnergy

namespace FixedRank.EdgeEnergy

open Finset

lemma one_sub_cos_sub_le (u v : ℝ) :
    1 - Real.cos (u - v) ≤ 2 * ((1 - Real.cos u) + (1 - Real.cos v)) := by
  rw [Real.cos_sub]
  nlinarith [sq_nonneg (Real.cos u + Real.cos v - 2), sq_nonneg (Real.sin u + Real.sin v),
    Real.sin_sq_add_cos_sq u, Real.sin_sq_add_cos_sq v]

theorem lag_energy (n h : ℕ) (hh : h ≤ n) (x y : ℝ) :
    ((n - h : ℕ) : ℝ) * (1 - Real.cos ((h : ℝ) * y)) ≤
      4 * ∑ i ∈ Finset.range n, (1 - Real.cos (x + (i : ℝ) * y)) := by
  have hpt : ∀ i ∈ Finset.range (n - h), 1 - Real.cos ((h : ℝ) * y) ≤
      2 * ((1 - Real.cos (x + ((h + i : ℕ) : ℝ) * y)) + (1 - Real.cos (x + (i : ℝ) * y))) := by
    intro i _
    have e : x + ((h + i : ℕ) : ℝ) * y - (x + (i : ℝ) * y) = (h : ℝ) * y := by
      push_cast; ring
    have key := one_sub_cos_sub_le (x + ((h + i : ℕ) : ℝ) * y) (x + (i : ℝ) * y)
    rw [e] at key
    exact key
  have hsum := Finset.sum_le_sum hpt
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, ← Finset.mul_sum,
    Finset.sum_add_distrib] at hsum
  have hA : ∑ i ∈ range (n - h), (1 - Real.cos (x + ((h + i : ℕ) : ℝ) * y)) ≤
      ∑ i ∈ range n, (1 - Real.cos (x + (i : ℝ) * y)) := by
    have hs := Finset.sum_range_add (fun i : ℕ => 1 - Real.cos (x + (i : ℝ) * y)) h (n - h)
    rw [Nat.add_sub_of_le hh] at hs
    have h0 : 0 ≤ ∑ i ∈ range h, (1 - Real.cos (x + (i : ℝ) * y)) :=
      Finset.sum_nonneg (fun i _ => sub_nonneg.mpr (Real.cos_le_one _))
    linarith
  have hB : ∑ i ∈ range (n - h), (1 - Real.cos (x + (i : ℝ) * y)) ≤
      ∑ i ∈ range n, (1 - Real.cos (x + (i : ℝ) * y)) := by
    have hs := Finset.sum_range_add (fun i : ℕ => 1 - Real.cos (x + (i : ℝ) * y)) (n - h) h
    rw [Nat.sub_add_cancel hh] at hs
    have h0 : 0 ≤ ∑ i ∈ range h, (1 - Real.cos (x + ((n - h + i : ℕ) : ℝ) * y)) :=
      Finset.sum_nonneg (fun i _ => sub_nonneg.mpr (Real.cos_le_one _))
    linarith
  linarith [hsum, hA, hB]

end FixedRank.EdgeEnergy

