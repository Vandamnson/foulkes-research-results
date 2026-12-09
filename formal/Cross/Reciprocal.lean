import Cross.Extract

/-! The two binary exponents can be exchanged without moving any
transverse letter, so their complementary coefficients coincide. -/
namespace FixedRank.Cross

theorem minor_swap {d : ℕ} {F : Exponent (d+2) → ℤ} (hs : Series.Symmetric F)
    (x r : ℕ) (v : Shape d) : minor F x r v = minor F r x v := by
  unfold minor
  refine congrArg (fun G : Exponent d → ℤ => Series.clear G (shifted v)) ?_
  funext p
  let q : Exponent (d+2) := Fin.cons (r : ℤ) (Fin.cons (x : ℤ) p)
  have he : q ∘ Equiv.swap 0 (Fin.succ (0 : Fin (d+2))) =
      (Fin.cons (x : ℤ) (Fin.cons (r : ℤ) p) : Exponent (d+2)) := by
    funext i
    rw [Function.comp_apply]
    cases i using Fin.cases with
    | zero => simp only [Equiv.swap_apply_left, q, Fin.cons_succ, Fin.cons_zero]
    | succ i =>
      cases i using Fin.cases with
      | zero => simp only [Equiv.swap_apply_right, q, Fin.cons_zero, Fin.cons_succ]
      | succ i =>
        have h₀ : i.succ.succ ≠ 0 := Fin.succ_ne_zero _
        have h₁ : i.succ.succ ≠ Fin.succ (0 : Fin (d+2)) := fun he => Fin.succ_ne_zero i (Fin.succ_inj.mp he)
        simp only [Equiv.swap_apply_of_ne_of_ne h₀ h₁, q, Fin.cons_succ]
  exact (congrArg F he.symm).trans (hs q _)

theorem raw_reverse {n g d x r : ℕ} (v : Shape d) (h : x+r+mass v = n*g) :
    PowerSeries.coeff r (rawSeries n g v) = PowerSeries.coeff x (rawSeries n g v) := by
  have h' : r+x+mass v = n*g := by rw [Nat.add_comm r x, h]
  rw [← minor_eq v h, ← minor_eq v h']
  exact minor_swap (Series.weights_symmetric n g _) x r v

end FixedRank.Cross
