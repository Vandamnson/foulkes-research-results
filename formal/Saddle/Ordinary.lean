import Saddle.Counterfamily

/-! The ordinary homogeneous monomial alphabet realizes every positive
row demand of the required total degree. The pure vertex costs are ordered
oppositely to the demands, including exact ties. -/
namespace FixedRank.Saddle
open Finset
noncomputable section
variable {n g : ℕ}

theorem response_eq_of_eq_at (t : Fin n → ℝ) {i j : Fin n} (he : t i = t j) :
    response (weight (g := g)) t i = response (weight (g := g)) t j := by
  have hs : t ∘ Equiv.swap i j = t := by
    funext k
    rw [Function.comp_apply]
    by_cases hi : k = i
    · rw [hi, Equiv.swap_apply_left, he]
    by_cases hj : k = j
    · rw [hj, Equiv.swap_apply_right, he]
    rw [Equiv.swap_apply_of_ne_of_ne hi hj]
  have hp := response_perm (g := g) (Equiv.swap i j) t i
  rwa [hs, Equiv.swap_apply_left] at hp

theorem response_eq_iff (hg : 0 < g) (t : Fin n → ℝ)
    (ht : ∀ v : Cell n g, 0 < cost weight t v) {i j : Fin n} :
    response (weight (g := g)) t i = response (weight (g := g)) t j ↔ t i = t j :=
  ⟨eq_of_response_eq_at hg t ht, response_eq_of_eq_at t⟩

theorem lt_of_response_lt (t : Fin n → ℝ) (ht : ∀ v : Cell n g, 0 < cost weight t v)
    {i j : Fin n} (hij : response (weight (g := g)) t j < response (weight (g := g)) t i) :
    t i < t j :=
  lt_of_le_of_ne (le_of_response_lt t ht hij)
    (fun h => hij.ne (response_eq_of_eq_at (g := g) t h.symm))

theorem monotone_cost (hg : 0 < g) (t : Fin n → ℝ)
    (ht : ∀ v : Cell n g, 0 < cost weight t v)
    (hr : Antitone (response (weight (g := g)) t)) : Monotone t := by
  intro i j hij
  rcases (hr hij).lt_or_eq with h | h
  · exact le_of_response_lt t ht h
  · exact (eq_of_response_eq_at hg t ht h.symm).le

/-- The total expected number of cells is m and the expected exponent
of each coordinate is its prescribed row demand. -/
theorem exists_ordinary (hg : 0 < g) (m : ℝ) (l : Fin (n+1) → ℝ)
    (hl : Antitone l) (hp : ∀ i, 0 < l i) (hs : (∑ i, l i) = m * g) :
    ∃ t : Fin (n+1) → ℝ, (∀ i, 0 < t i) ∧ Monotone t ∧
      (∀ v : Cell (n+1) g, 0 < cost weight t v) ∧
      (∀ i, response (weight (g := g)) t i = l i / g) ∧
      (∑ v : Cell (n+1) g, occupation (cost weight t v)) = m ∧
      ∀ i, (∑ v : Cell (n+1) g, (power v i : ℝ) * occupation (cost weight t v)) = l i := by
  have hg' : 0 < (g : ℝ) := by exact_mod_cast hg
  obtain ⟨t, ht, hc, hcal⟩ := exists_calibration (weight (n := n+1) (g := g))
    (fun i => l i / g) weight_nonneg (weight_sum hg) (weight_vertices hg)
    (fun i => div_pos (hp i) hg')
  have hr (i : Fin (n+1)) : response (weight (g := g)) t i = l i / g := by
    simpa only [response, occupation, mul_one_div] using hcal i
  have ho : Antitone (response (weight (g := g)) t) := by
    intro i j hij
    rw [hr, hr]
    exact div_le_div_of_nonneg_right (hl hij) hg'.le
  refine ⟨t, ht, monotone_cost hg t hc ho, hc, hr, ?_, ?_⟩
  · rw [← total_response hg t]
    calc
      _ = ∑ i, l i / (g : ℝ) := sum_congr rfl fun i _ => hr i
      _ = m := by rw [← sum_div, hs, mul_div_cancel_right₀ _ hg'.ne']
  · intro i
    rw [power_response hg, hr, mul_comm (g : ℝ), div_mul_cancel₀ _ hg'.ne']

/-- The unnormalized moment equations determine the vertex costs uniquely. -/
theorem ordinary_unique (hg : 0 < g) (t s : Fin n → ℝ)
    (ht : ∀ v : Cell n g, 0 < cost weight t v)
    (hs : ∀ v : Cell n g, 0 < cost weight s v)
    (he : ∀ i, (∑ v : Cell n g, (power v i : ℝ) * occupation (cost weight t v)) =
      ∑ v : Cell n g, (power v i : ℝ) * occupation (cost weight s v)) :
    t = s := by
  refine eq_of_response_eq weight t s (weight_vertices hg) ht hs fun i => ?_
  have hi := he i
  rw [power_response hg, power_response hg] at hi
  exact mul_left_cancel₀ (by exact_mod_cast hg.ne' : (g : ℝ) ≠ 0) hi

end
end FixedRank.Saddle
