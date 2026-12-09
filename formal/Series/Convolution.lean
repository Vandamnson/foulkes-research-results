import Series.Expansion

/-! Coefficient calculus for adjoining a homogeneous complete factor.
The same operator acts before and after multiplication by the alternant. -/
namespace FixedRank.Series
open Finset
variable {d n : ℕ}

theorem clear_timesH (j : ℕ) (F : Exponent d → ℤ) :
    clear (timesH j F) = timesH j (clear F) := by
  funext p
  unfold clear timesH
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun w _ => sum_congr rfl fun σ _ => ?_
  congr 2
  funext i
  omega

theorem homogeneous_timesH (j : ℕ) {F : Exponent d → ℤ} (hf : Homogeneous n F) :
    Homogeneous (n+j) (timesH j F) := by
  intro p h
  unfold timesH at h
  obtain ⟨w,hw,hw'⟩ := exists_ne_zero_of_sum_ne_zero h
  obtain ⟨hn,hs⟩ := hf _ hw'
  constructor
  · intro i
    have hi := hn i
    omega
  · rw [sum_sub_distrib,← Nat.cast_sum] at hs
    have hm : ∑ i, w i = j := (mem_monomials (j:=j) w).mp hw
    rw [hm] at hs
    omega

theorem symmetric_timesH (j : ℕ) {F : Exponent d → ℤ} (hf : Symmetric F) :
    Symmetric (timesH j F) := by
  intro p τ
  unfold timesH
  symm
  apply sum_bij' (fun w _ => w ∘ τ) (fun w _ => w ∘ τ.symm)
  · intro w hw
    exact (mem_monomials (j:=j) _).mpr ((Equiv.sum_comp τ w).trans ((mem_monomials (j:=j) _).mp hw))
  · intro w hw
    exact (mem_monomials (j:=j) _).mpr ((Equiv.sum_comp τ.symm w).trans ((mem_monomials (j:=j) _).mp hw))
  · intro w _
    funext i
    simp
  · intro w _
    funext i
    simp
  · intro w _
    exact (hf (fun i => p i - (w i : ℤ)) τ).symm

theorem timesH_commute (j k : ℕ) (F : Exponent d → ℤ) :
    timesH j (timesH k F) = timesH k (timesH j F) := by
  funext p
  unfold timesH
  rw [sum_comm]
  refine sum_congr rfl fun w _ => sum_congr rfl fun v _ => ?_
  exact congrArg F (funext fun i => sub_right_comm _ _ _)

end FixedRank.Series
