import EdgeTransfer.Transverse

namespace FixedRank.ScaleWeyl

theorem pair_relative {u v : ℂ} {A B d : ℝ} (ha : 0 ≤ A) (hb : 0 ≤ B) (hd : 0 ≤ d)
    (hu : ‖u - (A:ℂ)‖ ≤ A*d) (hv : ‖v - (B:ℂ)‖ ≤ B*d) :
    ‖u*v - ((A*B:ℝ):ℂ)‖ ≤ A*B*(d*(2+d)) ∧ ‖u*v‖ ≤ A*B*(1+d)^2 := by
  have hA : ‖(A:ℂ)‖ = A := by rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg ha]
  have hB : ‖(B:ℂ)‖ = B := by rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hb]
  have hAB : ‖((A*B:ℝ):ℂ)‖ = A*B := by
    rw [Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (mul_nonneg ha hb)]
  have key : u*v - ((A*B:ℝ):ℂ)
      = (u - (A:ℂ))*(v - (B:ℂ)) + (A:ℂ)*(v - (B:ℂ)) + (u - (A:ℂ))*(B:ℂ) := by
    push_cast
    ring
  have h1 : ‖u*v - ((A*B:ℝ):ℂ)‖ ≤ A*B*(d*(2+d)) := by
    rw [key]
    have t : ‖(u - (A:ℂ))*(v - (B:ℂ)) + (A:ℂ)*(v - (B:ℂ)) + (u - (A:ℂ))*(B:ℂ)‖
        ≤ ‖(u - (A:ℂ))*(v - (B:ℂ))‖ + ‖(A:ℂ)*(v - (B:ℂ))‖ + ‖(u - (A:ℂ))*(B:ℂ)‖ :=
      (norm_add_le _ _).trans (add_le_add (norm_add_le _ _) le_rfl)
    simp only [norm_mul, hA, hB] at t
    have e1 : ‖u - (A:ℂ)‖*‖v - (B:ℂ)‖ ≤ (A*d)*(B*d) :=
      mul_le_mul hu hv (norm_nonneg _) (mul_nonneg ha hd)
    have e2 : A*‖v - (B:ℂ)‖ ≤ A*(B*d) := mul_le_mul_of_nonneg_left hv ha
    have e3 : ‖u - (A:ℂ)‖*B ≤ (A*d)*B := mul_le_mul_of_nonneg_right hu hb
    have e4 : (A*d)*(B*d) + A*(B*d) + (A*d)*B = A*B*(d*(2+d)) := by ring
    exact (t.trans (add_le_add (add_le_add e1 e2) e3)).trans_eq e4
  refine ⟨h1, ?_⟩
  have h3 : ‖u*v‖ ≤ ‖u*v - ((A*B:ℝ):ℂ)‖ + ‖((A*B:ℝ):ℂ)‖ := by
    have h := norm_add_le (u*v - ((A*B:ℝ):ℂ)) ((A*B:ℝ):ℂ)
    rwa [sub_add_cancel] at h
  rw [hAB] at h3
  have e : A*B*(1+d)^2 = A*B*(d*(2+d)) + A*B := by ring
  exact (h3.trans (add_le_add h1 le_rfl)).trans_eq e.symm

end FixedRank.ScaleWeyl
