import Extraction.Factor

/-! Unit-degree monomials have a unique rare coordinate. For an exponent
vector `b : Fin n → ℕ` with total degree one, `pick j₀ b` is the unique
index carrying the single unit of mass, and the Fourier phase of `b`
reduces to the phase of that coordinate. A degree-zero exponent vector
has trivial phase. -/

namespace FixedRank.RareCells

open Finset

noncomputable section

variable {n : ℕ}

open Classical in
/-- The rare coordinate of an exponent vector: some index with positive
entry if one exists, otherwise the default `j₀`. -/
def pick (j₀ : Fin n) (b : Fin n → ℕ) : Fin n :=
  if h : ∃ j, 0 < b j then Classical.choose h else j₀

theorem pick_pos (j₀ : Fin n) (b : Fin n → ℕ) (h : ∃ j, 0 < b j) :
    0 < b (pick j₀ b) := by
  rw [pick, dite_eq_left h]
  exact Classical.choose_spec h

theorem exists_pos_of_sum_eq_one (b : Fin n → ℕ) (hb : ∑ j, b j = 1) :
    ∃ j, 0 < b j := by
  by_contra h
  push Not at h
  have h0 : ∑ j, b j = 0 :=
    Finset.sum_eq_zero fun j _ => Nat.le_zero.mp (h j)
  omega

theorem unit_occ (j₀ : Fin n) (b : Fin n → ℕ) (hb : ∑ j, b j = 1) (i : Fin n) :
    b i = if i = pick j₀ b then 1 else 0 := by
  have hp : 0 < b (pick j₀ b) := pick_pos j₀ b (exists_pos_of_sum_eq_one b hb)
  have hle : b (pick j₀ b) ≤ ∑ j, b j :=
    Finset.single_le_sum (fun j _ => Nat.zero_le (b j)) (Finset.mem_univ _)
  split_ifs with hi
  · rw [hi]
    omega
  · have hpair : b i + b (pick j₀ b) ≤ ∑ j, b j := by
      have hs := Finset.sum_pair (f := b) hi
      rw [← hs]
      exact Finset.sum_le_sum_of_subset (Finset.subset_univ _)
    omega

/-- Positive case: the rare coordinate carries the unit. -/
theorem unit_occ_pick (j₀ : Fin n) (b : Fin n → ℕ) (hb : ∑ j, b j = 1) :
    b (pick j₀ b) = 1 := by
  simpa using unit_occ j₀ b hb (pick j₀ b)

/-- Zero case: every other coordinate vanishes. -/
theorem unit_occ_ne (j₀ : Fin n) (b : Fin n → ℕ) (hb : ∑ j, b j = 1)
    (i : Fin n) (hi : i ≠ pick j₀ b) : b i = 0 := by
  simpa [hi] using unit_occ j₀ b hb i

theorem unit_phase (j₀ : Fin n) (b : Fin n → ℕ) (hb : ∑ j, b j = 1)
    (θ : Fin n → ℝ) :
    Extraction.phase θ b = Complex.exp (Complex.I * (θ (pick j₀ b) : ℂ)) := by
  unfold Extraction.phase
  rw [Finset.prod_eq_single (pick j₀ b)]
  · rw [unit_occ_pick j₀ b hb, pow_one]
  · intro i _ hi
    rw [unit_occ_ne j₀ b hb i hi, pow_zero]
  · intro h
    exact absurd (Finset.mem_univ _) h

theorem zero_phase (b : Fin n → ℕ) (hb : ∑ i, b i = 0) (θ : Fin n → ℝ) :
    Extraction.phase θ b = 1 := by
  unfold Extraction.phase
  refine Finset.prod_eq_one fun i _ => ?_
  rw [Finset.sum_eq_zero_iff.mp hb i (Finset.mem_univ i), pow_zero]

end

end FixedRank.RareCells

