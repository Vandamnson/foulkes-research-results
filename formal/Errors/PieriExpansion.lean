import Series.PieriRule
import Series.Expansion

/-! The coefficient form of Pieri determines the whole alternating
function, including exponents outside the shifted dominant chamber. -/
namespace FixedRank.Errors
open Series Finset
variable {d : ℕ}

theorem alternating_timesH (j : ℕ) {F : Exponent d → ℤ} (hf : Alternating F) :
    Alternating (timesH j F) := by
  intro p τ
  unfold timesH
  rw [Finset.sum_mul]
  symm
  apply sum_bij' (fun w _ => w ∘ τ) (fun w _ => w ∘ τ.symm)
  · intro w hw
    exact (mem_monomials (j := j) _).mpr
      ((Equiv.sum_comp τ w).trans ((mem_monomials (j := j) w).mp hw))
  · intro w hw
    exact (mem_monomials (j := j) _).mpr
      ((Equiv.sum_comp τ.symm w).trans ((mem_monomials (j := j) w).mp hw))
  · intro w _
    funext i
    simp
  · intro w _
    funext i
    simp
  · intro w _
    exact (hf (fun i => p i - (w i : ℤ)) τ).symm

private theorem numerator_below (m : Shape d) {p : Exponent d}
    (h : p (Fin.last d) < -(d : ℤ)) : numerator m p = 0 := by
  unfold numerator
  refine sum_eq_zero fun σ _ => ite_eq_right ?_
  intro he
  rw [he, Function.comp_apply, shifted] at h
  have := (σ (Fin.last d)).isLt
  omega

theorem pieri_expansion (j : ℕ) {m : Shape d} (hm : Antitone m) :
    ∃ S : Finset (Shape d),
      (∀ l, l ∈ S ↔ Antitone l ∧ mass l = mass m + j ∧ Interlaces l m) ∧
      ∀ p, timesH j (numerator m) p = ∑ l ∈ S, numerator l p := by
  classical
  let S := (monomials d (mass m + j)).filter fun l => Antitone l ∧ Interlaces l m
  have hS (l : Shape d) :
      l ∈ S ↔ Antitone l ∧ mass l = mass m + j ∧ Interlaces l m := by
    unfold S
    rw [mem_filter, mem_monomials]
    exact ⟨fun h => ⟨h.2.1, h.1, h.2.2⟩, fun h => ⟨h.2.1, h.1, h.2.2⟩⟩
  refine ⟨S, hS, ?_⟩
  let G := fun p => ∑ l ∈ S, numerator l p
  have hg : Alternating G := by
    intro p τ
    unfold G
    rw [Finset.sum_mul]
    exact sum_congr rfl fun l _ => numerator_alternating l p τ
  suffices he : timesH j (numerator m) = G from congrFun he
  apply Alternating.ext (alternating_timesH j (numerator_alternating m)) hg
  intro p hp
  unfold G
  by_cases hb : -(d : ℤ) ≤ p (Fin.last d)
  · obtain ⟨l, hl, rfl⟩ := shifted_of_strictAnti hp hb
    rw [timesH_numerator, horizontal_exact j l m hl hm]
    have hs : (∑ t ∈ S, numerator t (shifted l)) =
        ∑ t ∈ S, if l = t then (1 : ℤ) else 0 :=
      sum_congr rfl fun t ht => numerator_dominant hl ((hS t).mp ht).1
    rw [hs, sum_ite_eq S l (fun _ => (1 : ℤ))]
    simp only [hS l, hl, true_and]
  · have hzero : timesH j (numerator m) p = 0 := by
      unfold timesH
      refine sum_eq_zero fun w _ => numerator_below m ?_
      omega
    rw [hzero]
    symm
    exact sum_eq_zero fun t _ => numerator_below t (lt_of_not_ge hb)

end FixedRank.Errors
