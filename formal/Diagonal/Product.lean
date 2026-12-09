import Diagonal.Truncate

namespace FixedRank.Diagonal

open Finset Extraction

/-- A finite product of complex numbers of norm at most one has norm at most one. -/
theorem norm_prod_fin_le_one (n : ℕ) :
    ∀ (a : Fin n → ℂ), (∀ i, ‖a i‖ ≤ 1) → ‖∏ i, a i‖ ≤ 1 := by
  induction n with
  | zero =>
    intro a _
    simp
  | succ n ih =>
    intro a ha
    rw [Fin.prod_univ_succ, norm_mul]
    have h2 : ‖∏ i : Fin n, a i.succ‖ ≤ 1 :=
      ih (fun i => a i.succ) (fun i => ha i.succ)
    have h3 := mul_le_mul (ha 0) h2 (norm_nonneg _) zero_le_one
    linarith

/-- Telescoping bound for the difference of two finite products of factors of norm at most one. -/
theorem norm_prod_sub_prod_le (n : ℕ) :
    ∀ (a b : Fin n → ℂ), (∀ i, ‖a i‖ ≤ 1) → (∀ i, ‖b i‖ ≤ 1) →
      ∀ (ε : ℝ), (∀ i, ‖a i - b i‖ ≤ ε) →
        ‖∏ i, a i - ∏ i, b i‖ ≤ (n : ℝ) * ε := by
  induction n with
  | zero =>
    intro a b _ _ ε _
    simp
  | succ n ih =>
    intro a b ha hb ε h
    have hε : 0 ≤ ε := (norm_nonneg _).trans (h 0)
    have hA : ‖∏ i : Fin n, a i.succ - ∏ i : Fin n, b i.succ‖ ≤ (n : ℝ) * ε :=
      ih (fun i => a i.succ) (fun i => b i.succ) (fun i => ha i.succ)
        (fun i => hb i.succ) ε (fun i => h i.succ)
    have hB : ‖∏ i : Fin n, b i.succ‖ ≤ 1 :=
      norm_prod_fin_le_one n (fun i => b i.succ) (fun i => hb i.succ)
    have key : a 0 * ∏ i : Fin n, a i.succ - b 0 * ∏ i : Fin n, b i.succ =
        a 0 * (∏ i : Fin n, a i.succ - ∏ i : Fin n, b i.succ) +
          (a 0 - b 0) * ∏ i : Fin n, b i.succ := by
      ring
    rw [Fin.prod_univ_succ, Fin.prod_univ_succ, key]
    have h1 := mul_le_mul (ha 0) hA (norm_nonneg _) zero_le_one
    have h2 := mul_le_mul (h 0) hB (norm_nonneg _) hε
    have h3 := norm_add_le (a 0 * (∏ i : Fin n, a i.succ - ∏ i : Fin n, b i.succ))
      ((a 0 - b 0) * ∏ i : Fin n, b i.succ)
    rw [norm_mul, norm_mul] at h3
    push_cast
    linarith

theorem err_nonneg (t b : ℝ) : 0 ≤ err t b := by
  unfold err
  positivity

theorem product_bound {r : ℕ} {t : ℝ} (ht : 1 ≤ t) (u : Fin (r+1) → ℝ) (s : ℝ) :
    ‖atom t (u 0) s * (∏ i : Fin r, part t (u i.succ) s)
        - atom t (u 0) s * (∏ i : Fin r, full t (u i.succ))‖
      ≤ (r:ℝ) * err t (Real.pi/2) + 2 * Real.exp (-(t/2)*(Real.pi/2)^2) := by
  have hπ := Real.pi_pos
  have ht0 : 0 < t := by linarith
  have herr : 0 ≤ err t (Real.pi/2) := err_nonneg t (Real.pi/2)
  have hexp : 0 ≤ Real.exp (-(t/2)*(Real.pi/2)^2) := (Real.exp_pos _).le
  have hr : 0 ≤ (r:ℝ) * err t (Real.pi/2) := mul_nonneg (by positivity) herr
  have hatom : ‖atom t (u 0) s‖ ≤ 1 := by
    rw [atom_norm]
    have hneg : -(t/2) * s^2 ≤ 0 := by
      nlinarith [mul_nonneg ht0.le (sq_nonneg s)]
    exact (Real.exp_le_exp.mpr hneg).trans_eq Real.exp_zero
  by_cases hs : |s| ≤ Real.pi/2
  · have hdiff : ∀ i : Fin r,
        ‖part t (u i.succ) s - full t (u i.succ)‖ ≤ err t (Real.pi/2) :=
      fun i => part_bound (b := Real.pi/2) ht0 (by positivity) (u i.succ) s (by linarith)
    have hP : ‖∏ i : Fin r, part t (u i.succ) s - ∏ i : Fin r, full t (u i.succ)‖
        ≤ (r:ℝ) * err t (Real.pi/2) :=
      norm_prod_sub_prod_le r (fun i => part t (u i.succ) s) (fun i => full t (u i.succ))
        (fun i => part_norm ht0 _ _) (fun i => full_norm ht _) _ hdiff
    rw [← mul_sub, norm_mul]
    have h1 := mul_le_mul hatom hP (norm_nonneg _) zero_le_one
    linarith
  · have hs' : Real.pi/2 < |s| := not_le.mp hs
    have hsq : (Real.pi/2)^2 ≤ s^2 := by
      have h := sq_abs s
      nlinarith [abs_nonneg s]
    have hatom' : ‖atom t (u 0) s‖ ≤ Real.exp (-(t/2)*(Real.pi/2)^2) := by
      rw [atom_norm]
      apply Real.exp_le_exp.mpr
      nlinarith [mul_le_mul_of_nonneg_left hsq ht0.le]
    have hP1 : ‖∏ i : Fin r, part t (u i.succ) s‖ ≤ 1 :=
      norm_prod_fin_le_one r (fun i => part t (u i.succ) s) (fun i => part_norm ht0 _ _)
    have hF1 : ‖∏ i : Fin r, full t (u i.succ)‖ ≤ 1 :=
      norm_prod_fin_le_one r (fun i => full t (u i.succ)) (fun i => full_norm ht _)
    have h2 := (norm_sub_le (∏ i : Fin r, part t (u i.succ) s)
      (∏ i : Fin r, full t (u i.succ))).trans (add_le_add hP1 hF1)
    rw [← mul_sub, norm_mul]
    have h3 := mul_le_mul hatom' h2 (norm_nonneg _) hexp
    linarith

end FixedRank.Diagonal

