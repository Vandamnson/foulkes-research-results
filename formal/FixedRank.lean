import FixedRank.WideReduction
import FixedRank.Tableau
import FixedRank.Constrained
import FixedRank.BulkFamily
import FixedRank.MarkedRatio
import FixedRank.Center
import FixedRank.Comparisons
import FixedRank.Horizontal
import FixedRank.DropLast
import FixedRank.Expansion
import FixedRank.Reduction
import FixedRank.GapBounds

/-!
Core library for the fixed-rank investigation. The target proposition is
`FixedRank.FixedRankFoulkes`. The reduction theorem takes explicit estimates.
The separate representation-theoretic file is `FixedRank.Embedding`.
-/

namespace FixedRank

/-- The same target expressed using every exponent of each monomial. -/
def FullAsymptotic (rank : ℕ) : Prop :=
  ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape (rank-1),
    IsShape a b l → alternant a b l ≤ alternant b a l

theorem full_iff_compressed (rank : ℕ) :
    FullAsymptotic rank ↔ Asymptotic rank := by
  unfold FullAsymptotic Asymptotic Compare
  constructor
  · rintro ⟨N,h⟩
    refine ⟨N, fun a b ha hab l hl => ?_⟩
    have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
    rw [coeff_eq_alternant hl, coeff_eq_alternant hl']
    exact h a b ha hab l hl
  · rintro ⟨N,h⟩
    refine ⟨N, fun a b ha hab l hl => ?_⟩
    have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
    rw [← coeff_eq_alternant hl, ← coeff_eq_alternant hl']
    exact h a b ha hab l hl

theorem full_fixedRank_of_estimates (H : ∀ d, Estimates d) :
    ∀ rank : ℕ, 0 < rank → FullAsymptotic rank :=
  fun rank hr => (full_iff_compressed rank).mpr (fixedRank_of_estimates H rank hr)


/-- Compare the Schur coordinates of the two multiset characters in every
finite bialternant expansion. Existence is supplied by schur_exists. -/
def SchurAsymptotic (rank : ℕ) : Prop :=
  ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape (rank-1))) (c e : Shape (rank-1) → ℤ),
      SchurExpansion a b S c → SchurExpansion b a T e → ∀ l, c l ≤ e l

theorem schur_iff_compressed (rank : ℕ) :
    SchurAsymptotic rank ↔ Asymptotic rank := by
  constructor
  · rintro ⟨N,hN⟩
    refine ⟨N,fun a b ha hab l hl => ?_⟩
    obtain ⟨S,c,hc⟩ := schur_exists a b (rank-1)
    obtain ⟨T,e,he⟩ := schur_exists b a (rank-1)
    have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
    unfold Compare
    rw [schur_extraction hc hl, schur_extraction he hl']
    exact hN a b ha hab S T c e hc he l
  · rintro ⟨N,hN⟩
    refine ⟨N,fun a b ha hab S T c e hc he l => ?_⟩
    by_cases hl : IsShape a b l
    · have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
      rw [← schur_extraction hc hl, ← schur_extraction he hl']
      exact hN a b ha hab l hl
    · have hl' : ¬ IsShape b a l := fun h => hl ⟨h.1,h.2.trans (Nat.mul_comm b a)⟩
      rw [hc.2.1 l (fun hm => hl (hc.1 l hm)), he.2.1 l (fun hm => hl' (he.1 l hm))]

theorem schur_fixedRank_of_estimates (H : ∀ d, Estimates d) :
    ∀ rank : ℕ, 0 < rank → SchurAsymptotic rank :=
  fun rank hr => (schur_iff_compressed rank).mpr (fixedRank_of_estimates H rank hr)

end FixedRank

namespace FixedRank.Sample
variable {d : ℕ}

/-- A failure in the reduced domain has b strictly below the sum of
all rows after the first. The second row controls that sum. -/
theorem b_lt (x : Sample d) (hx : x.Admissible) : x.b < (d+2) * x.r := by
  apply lt_of_lt_of_le hx.2.2.2.1
  unfold mass
  calc
    _ ≤ ∑ _i : Fin (d+2), x.r := by
      refine Finset.sum_le_sum fun i _ => ?_
      exact hx.2.2.1.1 (show (1 : Fin (d+3)) ≤ i.succ by
        change (1 : Fin (d+3)).val ≤ i.succ.val
        simp [Fin.val_succ,Nat.mod_eq_of_lt (show 1 < d+3 by omega)])
    _ = _ := by simp

/-- In each subquadratic second-row regime b is also subquadratic.
This uses only the exact truncation, with no large-b theorem. -/
theorem small_b (x : Sample d) (hx : x.Admissible) {k n : ℕ}
    (hn : k * (d+2) ≤ n) (hr : n*x.r < x.a^2) : k*x.b < x.a^2 := by
  apply lt_of_le_of_lt _ hr
  calc
    _ ≤ k * ((d+2)*x.r) := Nat.mul_le_mul_left k (x.b_lt hx).le
    _ ≤ _ := by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ hn

/-- For thin tails any excess of b over the second part is sublinear in a. -/
theorem thin_b (x : Sample d) (hx : x.Admissible) {k n : ℕ}
    (hn : k * (d+1) ≤ n) (hs : n*x.s < x.a) : k*(x.b - x.r) < x.a := by
  have ht := hx.2.2.2.1
  rw [mass_tail] at ht
  have ht' : x.b < x.r + x.belowTwo := ht
  calc
    _ ≤ k * x.belowTwo := Nat.mul_le_mul_left _ (by omega)
    _ ≤ k * ((d+1)*x.s) := Nat.mul_le_mul_left k (x.belowTwo_bound hx.2.2.1)
    _ ≤ n*x.s := by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ hn
    _ < _ := hs

end FixedRank.Sample

namespace FixedRank

/-- An exact reformulation of the fixed-rank Schur target. The right side
is the remaining mathematical obligation. -/
theorem schur_iff_no_escape :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ¬ Escape (@Sample.Bad d) Sample.a Sample.r Sample.s := by
  rw [← fixedRank_iff_no_escape]
  exact ⟨fun h rank hr => (schur_iff_compressed rank).mp (h rank hr),
    fun h rank hr => (schur_iff_compressed rank).mpr (h rank hr)⟩

theorem schur_iff_no_wide_escape :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ¬ Escape (Failing (@Sample.Wide d)) Sample.a Sample.r Sample.s :=
  schur_iff_no_escape.trans (fixedRank_iff_no_escape.symm.trans fixedRank_iff_no_wide_escape)

end FixedRank

/-! A bounded central region for the scaled coordinates of Section 9. -/
namespace FixedRank
open Finset

variable {ι κ : Type*} {q C : ℕ} {w₀ w y : ι → ℤ}

/-- Distance from a real center measured in coordinate-dependent units. -/
noncomputable def radius (S : Finset κ) (i : κ → ι) (μ D : κ → ℝ) (v : ι → ℤ) :=
  ∑ j ∈ S, |(v (i j) : ℝ) - μ j| / D j

/-- In a shell of radius at most q+1, every rounded image has bounded
radius. The bound is independent of the scales above their lower bound. -/
theorem radius_bound (S : Finset κ) (i : κ → ι) (μ D : κ → ℝ)
    {m M : ℝ} (hm : 0 < m) (hd : ∀ j ∈ S, m ≤ D j) (hq : 1 ≤ q)
    (he : Rounded q C w₀ w y) (h₀ : radius S i μ D w₀ ≤ M)
    (hw : radius S i μ D w ≤ q + 1) :
    radius S i μ D y ≤ (S.card : ℝ) * (2 + M + C / m) := by
  have hq' : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hqpos : 0 < (q : ℝ) := by linarith
  have hlocal (v : ι → ℤ) (j : κ) (hj : j ∈ S) :
      |(v (i j) : ℝ) - μ j| / D j ≤ radius S i μ D v :=
    single_le_sum (f := fun k => |(v (i k) : ℝ) - μ k| / D k)
      (fun k hk => div_nonneg (abs_nonneg _) (hm.le.trans (hd k hk))) hj
  have hsum : radius S i μ D y ≤ ∑ _j ∈ S, (2 + M + (C : ℝ) / m) := by
    apply sum_le_sum
    intro j hj
    have hp := hm.trans_le (hd j hj)
    have h1 := abs_le.mp ((div_le_iff₀ hp).mp ((hlocal w j hj).trans hw))
    have h2 := abs_le.mp ((div_le_iff₀ hp).mp ((hlocal w₀ j hj).trans h₀))
    have h3 : -((q : ℝ) * C) ≤ ((w (i j) : ℝ) - w₀ (i j)) -
        (q : ℝ) * ((y (i j) : ℝ) - w₀ (i j)) ∧
        ((w (i j) : ℝ) - w₀ (i j)) - (q : ℝ) * ((y (i j) : ℝ) - w₀ (i j)) ≤
        (q : ℝ) * C := by exact_mod_cast he (i j)
    have h4 : (C : ℝ) ≤ (C : ℝ) / m * D j := by
      calc
        _ = (C : ℝ) / m * m := (div_mul_cancel₀ _ hm.ne').symm
        _ ≤ _ := mul_le_mul_of_nonneg_left (hd j hj) (div_nonneg (Nat.cast_nonneg _) hm.le)
    have h5 := mul_le_mul_of_nonneg_left h4 hqpos.le
    have h6 := mul_le_mul_of_nonneg_right hq' hp.le
    have h7 := mul_le_mul_of_nonneg_left h2.1 (sub_nonneg.mpr hq')
    have h8 := mul_le_mul_of_nonneg_left h2.2 (sub_nonneg.mpr hq')
    have h9 : 0 ≤ M * D j := by linarith only [h2.1,h2.2]
    apply (div_le_iff₀ hp).mpr
    apply abs_le.mpr
    constructor
    · apply le_of_mul_le_mul_left _ hqpos
      linarith only [h1.1,h3.2,h5,h6,h7,h9]
    · apply le_of_mul_le_mul_left _ hqpos
      linarith only [h1.2,h3.1,h5,h6,h8,h9]
  simpa only [sum_const,nsmul_eq_mul] using hsum

end FixedRank
