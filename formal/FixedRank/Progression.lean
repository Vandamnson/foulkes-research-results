import FixedRank.Horizontal

/-! A collision between two descending arithmetic progressions.
Every term in the i-th progression is at least -d and at most p 0.
The number of terms counted with multiplicity exceeds the interval size. -/

namespace FixedRank

theorem progression_hit {d m : ℕ} (p : Exponent d) (w : Shape d) (hp : StrictAnti p)
    (hm : 0 < m) (hl : ∀ i, -(d : ℤ) ≤ p i - (m : ℤ) * w i)
    (hj : p 0 < (mass w : ℤ)) :
    ∃ (i j : Fin (d+1)) (k : ℕ), i < j ∧ p i = p j + (m : ℤ)*k ∧ k ≤ w i := by
  have hm' : 0 < (m : ℤ) := by omega
  have lower (i : Fin (d+1)) (x : Fin (w i + 1)) :
      0 ≤ p i - (m : ℤ) * x.val + d := by
    have hx : (x.val : ℤ) ≤ w i := by omega
    have := mul_le_mul_of_nonneg_left hx hm'.le
    have := hl i
    omega
  let f : (Σ i, Fin (w i + 1)) → Fin (mass w + d) := fun ⟨i,x⟩ =>
    ⟨(p i - (m : ℤ) * x.val + d).toNat, by
      have := hp.antitone (Fin.zero_le i)
      have := lower i x
      have := mul_nonneg hm'.le (show 0 ≤ (x.val : ℤ) by omega)
      omega⟩
  have collision (i j : Fin (d+1)) (x : Fin (w i+1)) (y : Fin (w j+1))
      (hij : i < j) (he : p i - (m : ℤ)*x.val = p j - (m : ℤ)*y.val) :
      ∃ (i j : Fin (d+1)) (k : ℕ), i < j ∧ p i = p j + (m : ℤ)*k ∧ k ≤ w i := by
    have hxy : y.val ≤ x.val := by
      by_contra hn
      have hle : (x.val : ℤ) ≤ y.val := by omega
      have := mul_le_mul_of_nonneg_left hle hm'.le
      have := hp hij
      omega
    refine ⟨i,j,x.val-y.val,hij,?_,by omega⟩
    rw [Nat.cast_sub hxy, mul_sub]
    omega
  by_contra hn
  have hf : Function.Injective f := by
    rintro ⟨i,x⟩ ⟨j,y⟩ h
    have he := congrArg Fin.val h
    change (p i - (m : ℤ) * x.val + d).toNat = (p j - (m : ℤ) * y.val + d).toNat at he
    have hx := lower i x
    have hy := lower j y
    have hxy : p i - (m : ℤ)*x.val = p j - (m : ℤ)*y.val := by omega
    rcases lt_trichotomy i j with hij | rfl | hji
    · exact (hn (collision i j x y hij hxy)).elim
    · have hmul : (m : ℤ) * x.val = (m : ℤ) * y.val := by omega
      have := mul_left_cancel₀ hm'.ne' hmul
      have ht : x = y := Fin.ext (by omega)
      rw [ht]
    · exact (hn (collision j i y x hji hxy.symm)).elim
  have hcard := Fintype.card_le_of_injective f hf
  simp only [Fintype.card_sigma,Fintype.card_fin,Finset.sum_add_distrib,
    Finset.sum_const,Finset.card_univ,smul_eq_mul,mul_one] at hcard
  unfold mass at hcard
  omega

end FixedRank
