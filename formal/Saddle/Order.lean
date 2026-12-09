import Saddle.Alphabet
import Saddle.Unique

namespace FixedRank.Saddle

variable {n g : ℕ}

/-- Permuting the letters of `t` corresponds to permuting the coordinates of the cell. -/
theorem cost_perm (σ : Equiv.Perm (Fin n)) (t : Fin n → ℝ) (k : Cell n g) :
    cost (weight (g := g)) (t ∘ σ) k = cost (weight (g := g)) t (permCell σ.symm k) := by
  unfold cost
  conv_rhs => rw [← Equiv.sum_comp σ]
  simp only [weight_permCell, Equiv.symm_apply_apply, Function.comp_apply]

/-- Permuting the letters of `t` permutes the responses. -/
theorem response_perm (σ : Equiv.Perm (Fin n)) (t : Fin n → ℝ) (i : Fin n) :
    response (weight (g := g)) (t ∘ σ) i = response (weight (g := g)) t (σ i) := by
  unfold response
  simp only [cost_perm]
  conv_rhs => rw [← Equiv.sum_comp (permCell (g := g) σ.symm)]
  simp only [weight_permCell, Equiv.symm_apply_apply]

/-- Positivity of costs is preserved by permuting the letters. -/
theorem cost_pos_perm (σ : Equiv.Perm (Fin n)) (t : Fin n → ℝ)
    (ht : ∀ k : Cell n g, 0 < cost (weight (g := g)) t k) :
    ∀ k : Cell n g, 0 < cost (weight (g := g)) (t ∘ σ) k := fun k => by
  rw [cost_perm]
  exact ht _

/-- On the homogeneous alphabet with positive costs, a strictly larger response
forces a weakly smaller value. -/
theorem le_of_response_lt (t : Fin n → ℝ)
    (ht : ∀ k : Cell n g, 0 < cost (weight (g := g)) t k) {i j : Fin n}
    (hij : response (weight (g := g)) t j < response (weight (g := g)) t i) :
    t i ≤ t j := by
  by_cases hne : i = j
  · subst hne
    exact absurd hij (lt_irrefl _)
  have hs := cost_pos_perm (g := g) (Equiv.swap i j) t ht
  have hP := pairing_nonpos (weight (g := g)) t (t ∘ Equiv.swap i j) ht hs
  have hzero : ∀ l ∈ (Finset.univ : Finset (Fin n)), l ∉ ({i, j} : Finset (Fin n)) →
      (t l - (t ∘ Equiv.swap i j) l) *
        (response (weight (g := g)) t l -
          response (weight (g := g)) (t ∘ Equiv.swap i j) l) = 0 := by
    intro l _ hl
    rw [Finset.mem_insert, Finset.mem_singleton, not_or] at hl
    rw [response_perm, Function.comp_apply, Equiv.swap_apply_of_ne_of_ne hl.1 hl.2,
      sub_self, zero_mul]
  rw [← Finset.sum_subset (Finset.subset_univ _) hzero, Finset.sum_pair hne] at hP
  simp only [response_perm, Function.comp_apply, Equiv.swap_apply_left,
    Equiv.swap_apply_right] at hP
  by_contra h
  rw [not_le] at h
  nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hij)]

/-- Contrapositive form: a strictly larger value forces a weakly smaller response. -/
theorem response_le_of_lt (t : Fin n → ℝ)
    (ht : ∀ k : Cell n g, 0 < cost (weight (g := g)) t k) {i j : Fin n}
    (hij : t j < t i) :
    response (weight (g := g)) t i ≤ response (weight (g := g)) t j := by
  by_contra h
  rw [not_le] at h
  exact absurd (le_of_response_lt (g := g) t ht h) (not_le.mpr hij)

/-- Equal responses at two letters force equal values (positive degree). -/
theorem eq_of_response_eq_at (hg : 0 < g) (t : Fin n → ℝ)
    (ht : ∀ k : Cell n g, 0 < cost (weight (g := g)) t k) {i j : Fin n}
    (hij : response (weight (g := g)) t i = response (weight (g := g)) t j) :
    t i = t j := by
  have hs := cost_pos_perm (g := g) (Equiv.swap i j) t ht
  have hr : ∀ l, response (weight (g := g)) t l =
      response (weight (g := g)) (t ∘ Equiv.swap i j) l := by
    intro l
    rw [response_perm]
    by_cases hli : l = i
    · subst hli
      rw [Equiv.swap_apply_left, hij]
    · by_cases hlj : l = j
      · subst hlj
        rw [Equiv.swap_apply_right, hij]
      · rw [Equiv.swap_apply_of_ne_of_ne hli hlj]
  have h := eq_of_response_eq (weight (g := g)) t (t ∘ Equiv.swap i j)
    (weight_vertices hg) ht hs hr
  have hi := congrFun h i
  rwa [Function.comp_apply, Equiv.swap_apply_left] at hi

end FixedRank.Saddle

