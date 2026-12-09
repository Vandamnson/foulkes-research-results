import Cross.Reciprocal

/-! Permit both initial exponents to be integers. When a strip shift
reaches a negative exponent the whole slice vanishes, including at
the boundary of the shifted polynomial. -/
namespace FixedRank.Cross
open Finset
noncomputable section
variable {n g d : ℕ} {x y : ℤ}

def face (n g : ℕ) (x y : ℤ) (p : Exponent d) : ℤ :=
  Series.clear (fun q => Series.weights n g (Fin.cons x (Fin.cons y q))) p

theorem face_alt (n g d : ℕ) (x y : ℤ) : Alternating (d:=d) (face n g x y) :=
  Series.alt_clear (restrict_symm (restrict_symm (Series.weights_symmetric n g _) x) y)

theorem face_bound (n g d : ℕ) (x y : ℤ) (p : Exponent d) (h : face n g x y p ≠ 0) :
    ∀ i, -(d:ℤ) ≤ p i :=
  clear_bound (fun q => Series.weights n g (Fin.cons x (Fin.cons y q))) (by
    intro q hq i
    simpa only [Fin.cons_succ] using (Series.weights_homogeneous n g _ _ hq).1 i.succ.succ)
    p h

theorem face_support {p : Exponent d} (h : face n g x y p ≠ 0) : 0 ≤ x ∧ 0 ≤ y := by
  unfold face Series.clear at h
  obtain ⟨σ,_,hs⟩ := exists_ne_zero_of_sum_ne_zero h
  have hh := (Series.weights_homogeneous n g _ _ (right_ne_zero_of_mul hs)).1
  exact ⟨by simpa only [Fin.cons_zero] using hh 0,
    by simpa only [Fin.cons_succ,Fin.cons_zero] using hh (Fin.succ 0)⟩

theorem face_swap (n g : ℕ) (x y : ℤ) (v : Shape d) :
    face n g x y (shifted v) = face n g y x (shifted v) := by
  by_cases h : 0 ≤ x ∧ 0 ≤ y
  · lift x to ℕ using h.1
    lift y to ℕ using h.2
    exact minor_swap (Series.weights_symmetric n g _) x y v
  · have h₁ : face n g x y (shifted v) = 0 := by
      by_contra h'
      exact h (face_support h')
    have h₂ : face n g y x (shifted v) = 0 := by
      by_contra h'
      exact h (face_support h').symm
    rw [h₁,h₂]

theorem face_coeff (v : Shape d) (r : ℕ)
    (h : x + r + mass v = (n:ℤ)*g) :
    face n g x r (shifted v) = PowerSeries.coeff r (rawSeries n g v) := by
  by_cases hx : 0 ≤ x
  · lift x to ℕ using hx
    exact minor_eq v (by exact_mod_cast h)
  · have hn : n*g < r + mass v := by
      have : ((n*g:ℕ):ℤ) = (n:ℤ)*g := by simp
      omega
    rw [raw_zero _ _ _ _ hn]
    by_contra h'
    exact hx (face_support h').1

theorem face_shift (v : Shape d) (i j : ℕ) (hj : j ≤ d+1)
    (hy : y = (i:ℤ)+j-(d+1:ℕ)) (h : x+y+mass v = (n:ℤ)*g) :
    face n g x y (shifted v) =
      PowerSeries.coeff i (PowerSeries.X^(d+1-j) * rawSeries n g v) := by
  rw [PowerSeries.coeff_X_pow_mul']
  split_ifs with hi
  · have he : y = ((i-(d+1-j):ℕ):ℤ) := by omega
    rw [he] at h ⊢
    exact face_coeff v _ h
  · by_contra h'
    have := (face_support h').2
    omega

end
end FixedRank.Cross
