import Cross.Peel
import Cross.Vertical
import Series.Expansion
import Mathlib.GroupTheory.Perm.Fin

/-! Strip expansion after peeling off the first coordinate. Fixing the first
coordinate of a symmetric system gives a symmetric system on the tail. Its
cleared form is alternating and bounded below by `-d`, so the vertical strip
summation applies. -/

namespace FixedRank.Cross
open Thin Series Finset

/-- Fixing the first coordinate of a symmetric system gives a symmetric
system in the remaining coordinates. A tail permutation extends to the full
rank by fixing `0`. -/
theorem restrict_symm {d : ℕ} {F : Exponent (d+1) → ℤ} (hs : Series.Symmetric F) (z : ℤ) :
    Series.Symmetric (d:=d) (fun p => F (Fin.cons z p)) := by
  intro p τ
  have h : (Fin.cons z (p ∘ τ) : Exponent (d+1)) =
      (Fin.cons z p : Exponent (d+1)) ∘
        (Equiv.Perm.decomposeFin.symm (0, τ) : Equiv.Perm (Fin (d+1+1))) := by
    funext i
    cases i using Fin.cases <;> simp
  exact (congrArg F h).trans (hs _ _)

/-- A nonzero cleared value forces every coordinate to be at least `-d`,
because the largest Weyl shift is `d`. -/
theorem clear_bound {d : ℕ} (G : Exponent d → ℤ) (hG : ∀ p, G p ≠ 0 → ∀ i, 0 ≤ p i)
    (p : Exponent d) (h : Series.clear G p ≠ 0) : ∀ i, -(d:ℤ) ≤ p i := by
  intro i
  unfold Series.clear at h
  obtain ⟨σ, _, hσ⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  have hw := right_ne_zero_of_mul hσ
  have h1 : 0 ≤ p i + ((σ i).val : ℤ) := hG _ hw i
  have h2 : (σ i).val ≤ d := Nat.le_of_lt_succ (σ i).isLt
  have h3 : ((σ i).val : ℤ) ≤ (d:ℤ) := by exact_mod_cast h2
  omega

theorem head {d : ℕ} (l : Shape (d+1)) (hl : Antitone (tail l)) (F : Exponent (d+1) → ℤ)
    (hs : Series.Symmetric F) (hn : ∀ p, F p ≠ 0 → ∀ i, 0 ≤ p i) :
    Series.clear F (shifted l) = ∑ t ∈ below (tail l), if Vertical (tail l) t then
      (-1:ℤ)^(mass (tail l) - mass t) *
        Series.clear (fun p => F (Fin.cons ((l 0:ℤ) + ↑(mass (tail l) - mass t)) p))
          (shifted t) else 0 :=
  (peel F l).trans
    (vertical_sum (tail l) hl
      (fun k => Series.clear (fun q => F (Fin.cons ((l 0:ℤ) + (k:ℤ)) q)))
      (fun k => Series.alt_clear (restrict_symm hs ((l 0:ℤ) + (k:ℤ))))
      (fun k p hp =>
        clear_bound (fun q => F (Fin.cons ((l 0:ℤ) + (k:ℤ)) q))
          (fun q hq i => by simpa using hn _ hq i.succ) p hp))

end FixedRank.Cross
