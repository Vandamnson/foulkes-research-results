import Extraction.MixedSign

/-! Signed extraction with Weyl weights built from real radii.

`weylRadius r σ` is the signed Weyl ratio for an arbitrary real radius vector `r`.
At the natural vector `ω` it is exactly `rowWeight ω σ`. It is invariant under a common
nonzero rescaling of the radii; positivity of `r` is not needed for this. When `ω` is
positive, the weights depend continuously on `r` at `ω`. The total error is therefore
small near `ω`. `actualSigned` uses these weights on the same atoms as `mixedSigned`, and
its distance from `mixedSigned` is bounded by the total weight error when every atom has
real part of absolute value at most one. No model limit is assumed. -/

namespace FixedRank.Extraction
open Finset
noncomputable section
universe u
variable {ι : Type u} {n : ℕ}

/-! ### Generic finite sum and product continuity helpers -/

/-- A finite product of functions that are continuous at a point is continuous there. -/
theorem weyl_continuousAt_prod {α : Type*} [TopologicalSpace α] {κ : Type*} [DecidableEq κ]
    (f : κ → α → ℝ) (a : α) (s : Finset κ) :
    (∀ i ∈ s, ContinuousAt (f i) a) → ContinuousAt (fun x => ∏ i ∈ s, f i x) a := by
  refine Finset.induction_on s ?_ ?_
  · intro _
    simp only [prod_empty]
    exact continuousAt_const
  · intro j s hj ih h
    simp only [prod_insert hj]
    exact (h j (mem_insert_self j s)).mul (ih fun i hi => h i (mem_insert_of_mem hi))

/-- A finite sum of functions that are continuous at a point is continuous there. -/
theorem weyl_continuousAt_sum {α : Type*} [TopologicalSpace α] {κ : Type*} [DecidableEq κ]
    (f : κ → α → ℝ) (a : α) (s : Finset κ) :
    (∀ i ∈ s, ContinuousAt (f i) a) → ContinuousAt (fun x => ∑ i ∈ s, f i x) a := by
  refine Finset.induction_on s ?_ ?_
  · intro _
    simp only [sum_empty]
    exact continuousAt_const
  · intro j s hj ih h
    simp only [sum_insert hj]
    exact (h j (mem_insert_self j s)).add (ih fun i hi => h i (mem_insert_of_mem hi))

/-! ### Weyl weights for real radii -/

/-- Signed Weyl ratio for a real radius vector. -/
def weylRadius (r : Fin n → ℝ) (σ : Equiv.Perm (Fin n)) : ℝ :=
  ((Equiv.Perm.sign σ : ℤ) : ℝ) * ∏ i, r i ^ i.val / r i ^ (σ i).val

/-- At the natural vector `ω` the Weyl weight is the row weight. -/
theorem weylRadius_natCast (ω : Fin n → ℕ) (σ : Equiv.Perm (Fin n)) :
    weylRadius (fun i => (ω i : ℝ)) σ = rowWeight ω σ :=
  rfl

theorem weylRadius_eq_div (r : Fin n → ℝ) (σ : Equiv.Perm (Fin n)) :
    weylRadius r σ =
      ((Equiv.Perm.sign σ : ℤ) : ℝ) * ((∏ i, r i ^ i.val) / ∏ i, r i ^ (σ i).val) := by
  unfold weylRadius
  rw [prod_div_distrib]

/-- Invariance under a common nonzero scalar. The powers of `c` cancel because `σ`
permutes the exponents. Positivity of `r` is not required. -/
theorem weylRadius_smul (r : Fin n → ℝ) (c : ℝ) (hc : c ≠ 0) (σ : Equiv.Perm (Fin n)) :
    weylRadius (fun i => c * r i) σ = weylRadius r σ := by
  rw [weylRadius_eq_div, weylRadius_eq_div]
  simp only [mul_pow, prod_mul_distrib]
  have hσ : ∏ i, c ^ (σ i).val = ∏ i : Fin n, c ^ i.val :=
    Equiv.prod_comp σ (fun j : Fin n => c ^ j.val)
  have hC : (∏ i : Fin n, c ^ i.val) ≠ 0 :=
    prod_ne_zero_iff.mpr fun i _ => pow_ne_zero _ hc
  rw [hσ, mul_div_mul_left _ _ hC]

/-- Invariance under a positive scalar. -/
theorem weylRadius_smul_of_pos (r : Fin n → ℝ) {c : ℝ} (hc : 0 < c) (σ : Equiv.Perm (Fin n)) :
    weylRadius (fun i => c * r i) σ = weylRadius r σ :=
  weylRadius_smul r c hc.ne' σ

/-- A nonzero rescaling of the natural vector still gives the row weight. -/
theorem weylRadius_smul_natCast (ω : Fin n → ℕ) (c : ℝ) (hc : c ≠ 0)
    (σ : Equiv.Perm (Fin n)) :
    weylRadius (fun i => c * (ω i : ℝ)) σ = rowWeight ω σ :=
  (weylRadius_smul (fun i => (ω i : ℝ)) c hc σ).trans (weylRadius_natCast ω σ)

/-- Each Weyl weight is continuous in the radii at a positive natural vector. -/
theorem weylRadius_continuousAt (ω : Fin n → ℕ) (hω : ∀ i, 0 < ω i)
    (σ : Equiv.Perm (Fin n)) :
    ContinuousAt (fun r : Fin n → ℝ => weylRadius r σ) (fun i => (ω i : ℝ)) := by
  have hfac : ∀ i ∈ (univ : Finset (Fin n)),
      ContinuousAt ((fun (i : Fin n) (r : Fin n → ℝ) => r i ^ i.val / r i ^ (σ i).val) i)
        (fun i => (ω i : ℝ)) := by
    intro i _
    have hcoord : Continuous fun r : Fin n → ℝ => r i := continuous_apply i
    have h0 : (ω i : ℝ) ^ (σ i).val ≠ 0 :=
      pow_ne_zero _ (Nat.cast_ne_zero.mpr (hω i).ne')
    exact (hcoord.pow i.val).continuousAt.div (hcoord.pow (σ i).val).continuousAt h0
  have hprod : ContinuousAt (fun r : Fin n → ℝ => ∏ i, r i ^ i.val / r i ^ (σ i).val)
      (fun i => (ω i : ℝ)) :=
    weyl_continuousAt_prod
      (fun (i : Fin n) (r : Fin n → ℝ) => r i ^ i.val / r i ^ (σ i).val) _ univ hfac
  unfold weylRadius
  exact continuousAt_const.mul hprod

/-! ### Total weight error -/

/-- Total absolute difference between the Weyl weights at `r` and the row weights. -/
def weylRadiusError (ω : Fin n → ℕ) (r : Fin n → ℝ) : ℝ :=
  ∑ σ : Equiv.Perm (Fin n), |weylRadius r σ - rowWeight ω σ|

theorem weylRadiusError_nonneg (ω : Fin n → ℕ) (r : Fin n → ℝ) :
    0 ≤ weylRadiusError ω r :=
  sum_nonneg fun _ _ => abs_nonneg _

theorem weylRadiusError_natCast (ω : Fin n → ℕ) :
    weylRadiusError ω (fun i => (ω i : ℝ)) = 0 := by
  unfold weylRadiusError
  simp only [weylRadius_natCast, sub_self, abs_zero, sum_const_zero]

theorem weylRadiusError_continuousAt (ω : Fin n → ℕ) (hω : ∀ i, 0 < ω i) :
    ContinuousAt (weylRadiusError ω) (fun i => (ω i : ℝ)) := by
  have hσ : ∀ σ ∈ (univ : Finset (Equiv.Perm (Fin n))),
      ContinuousAt
        ((fun (σ : Equiv.Perm (Fin n)) (r : Fin n → ℝ) => |weylRadius r σ - rowWeight ω σ|) σ)
        (fun i => (ω i : ℝ)) := by
    intro σ _
    exact ((weylRadius_continuousAt ω hω σ).sub continuousAt_const).abs
  have h := weyl_continuousAt_sum
    (fun (σ : Equiv.Perm (Fin n)) (r : Fin n → ℝ) => |weylRadius r σ - rowWeight ω σ|)
    (fun i => (ω i : ℝ)) univ hσ
  exact h

/-- Near a positive natural vector, the total Weyl weight error is small. -/
theorem weylRadius_close (ω : Fin n → ℕ) (hω : ∀ i, 0 < ω i) {ε : ℝ} (hε : 0 < ε) :
    ∃ η > 0, ∀ r : Fin n → ℝ, (∀ i, |r i - (ω i : ℝ)| ≤ η) →
      ∑ σ, |weylRadius r σ - rowWeight ω σ| ≤ ε := by
  obtain ⟨δ, hδ, hball⟩ :=
    Metric.continuousAt_iff.mp (weylRadiusError_continuousAt ω hω) ε hε
  refine ⟨δ / 2, half_pos hδ, fun r hr => ?_⟩
  have hle : dist r (fun i => (ω i : ℝ)) ≤ δ / 2 :=
    (dist_pi_le_iff (half_pos hδ).le).2 fun i => by
      rw [Real.dist_eq]
      exact hr i
  have hdist : dist r (fun i => (ω i : ℝ)) < δ := by linarith
  have h := hball hdist
  rw [weylRadiusError_natCast, Real.dist_eq, sub_zero] at h
  exact (le_abs_self _).trans h.le

/-! ### Signed extraction with real Weyl weights -/

/-- Signed extraction using the real-radius Weyl weights on the same atoms as
`mixedSigned`. -/
def actualSigned (S : Finset ι) (m : ι → ℝ) (z : ι → (Fin n → ℝ) → ℂ)
    (ω : Fin n → ℕ) (r : Fin n → ℝ) : ℝ :=
  ∑ σ, weylRadius r σ * (mixedAtom S m z (shiftedIndex ω σ)).re

theorem actualSigned_natCast (S : Finset ι) (m : ι → ℝ) (z : ι → (Fin n → ℝ) → ℂ)
    (ω : Fin n → ℕ) :
    actualSigned S m z ω (fun i => (ω i : ℝ)) = mixedSigned S m z ω :=
  rfl

theorem actualSigned_sub_mixedSigned (S : Finset ι) (m : ι → ℝ)
    (z : ι → (Fin n → ℝ) → ℂ) (ω : Fin n → ℕ) (r : Fin n → ℝ) :
    actualSigned S m z ω r - mixedSigned S m z ω =
      ∑ σ, (weylRadius r σ - rowWeight ω σ) * (mixedAtom S m z (shiftedIndex ω σ)).re := by
  unfold actualSigned mixedSigned
  rw [← sum_sub_distrib]
  refine sum_congr rfl fun σ _ => ?_
  ring

/-- If every atom has real part of absolute value at most one, the two signed
extractions differ by at most the total weight error. -/
theorem actualSigned_sub_mixedSigned_le (S : Finset ι) (m : ι → ℝ)
    (z : ι → (Fin n → ℝ) → ℂ) (ω : Fin n → ℕ) (r : Fin n → ℝ)
    (hA : ∀ σ : Equiv.Perm (Fin n), |(mixedAtom S m z (shiftedIndex ω σ)).re| ≤ 1) :
    |actualSigned S m z ω r - mixedSigned S m z ω| ≤
      ∑ σ, |weylRadius r σ - rowWeight ω σ| := by
  rw [actualSigned_sub_mixedSigned]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun σ _ => ?_)
  rw [abs_mul]
  exact mul_le_of_le_one_right (abs_nonneg _) (hA σ)

/-- For radii close enough to a positive natural vector, the two signed extractions
are within `ε` of each other, given bounded atoms. -/
theorem actualSigned_close (S : Finset ι) (m : ι → ℝ) (z : ι → (Fin n → ℝ) → ℂ)
    (ω : Fin n → ℕ) (hω : ∀ i, 0 < ω i)
    (hA : ∀ σ : Equiv.Perm (Fin n), |(mixedAtom S m z (shiftedIndex ω σ)).re| ≤ 1)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ η > 0, ∀ r : Fin n → ℝ, (∀ i, |r i - (ω i : ℝ)| ≤ η) →
      |actualSigned S m z ω r - mixedSigned S m z ω| ≤ ε := by
  obtain ⟨η, hη, h⟩ := weylRadius_close ω hω hε
  exact ⟨η, hη, fun r hr => (actualSigned_sub_mixedSigned_le S m z ω r hA).trans (h r hr)⟩

end

end FixedRank.Extraction

