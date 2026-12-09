import FixedRank.Pieri
import FixedRank.Expansion

/-! Multiply a cleared Schur expansion by h_j. The vanishing theorem
works for arbitrary signed expansion coefficients, without a positivity
hypothesis on the other factor. -/
namespace FixedRank
noncomputable section
open Finset
variable {d : ℕ}

def monomials (d j : ℕ) : Finset (Shape d) :=
  (univ.image fun w : Fin (d+1) → Fin (j+1) =>
    (fun i => (w i).val : Shape d)).filter (fun w => mass w = j)

theorem mem_monomials {j : ℕ} (w : Shape d) : w ∈ monomials d j ↔ mass w = j := by
  unfold monomials
  rw [mem_filter]
  refine ⟨And.right, fun h => ⟨?_,h⟩⟩
  exact mem_image.mpr ⟨fun i => ⟨w i,Nat.lt_succ_of_le ((slot_le_mass w i).trans_eq h)⟩,
    mem_univ _,rfl⟩

def timesH (j : ℕ) (F : Exponent d → ℤ) (p : Exponent d) : ℤ :=
  ∑ w ∈ monomials d j, F (fun i => p i - w i)

theorem shift_sum (l : Shape d) :
    (∑ i, shifted l i) = (mass l : ℤ) - ∑ i : Fin (d+1), (i.val : ℤ) := by
  simp [mass,shifted,Finset.sum_sub_distrib]

private theorem horizontal_sum (j : ℕ) (l m : Shape d) (σ : Equiv.Perm (Fin (d+1))) :
    (∑ w ∈ monomials d j, if (fun i => shifted l i - (w i : ℤ)) = shifted m ∘ σ
      then (Equiv.Perm.sign σ : ℤ) else 0) =
      if mass l = mass m + j ∧ ∀ i, shifted m (σ i) ≤ shifted l i
      then (Equiv.Perm.sign σ : ℤ) else 0 := by
  let v : Shape d := fun i => (shifted l i - shifted m (σ i)).toNat
  have hmass (w : Shape d) (he : (fun i => shifted l i - (w i : ℤ)) = shifted m ∘ σ) :
      mass l = mass m + mass w := by
    have h := congrArg (fun p : Exponent d => ∑ i, p i) he
    change (∑ i, (shifted l i - (w i : ℤ))) = ∑ i, shifted m (σ i) at h
    rw [sum_sub_distrib, Equiv.sum_comp σ (shifted m),← Nat.cast_sum,shift_sum,shift_sum] at h
    change (mass l : ℤ) - _ - (mass w : ℤ) = _ at h
    omega
  split
  next h =>
    have he : (fun i => shifted l i - (v i : ℤ)) = shifted m ∘ σ := by
      funext i
      have := h.2 i
      dsimp only [v,Function.comp_apply]
      omega
    have hmem : v ∈ monomials d j := (mem_monomials _).mpr (by
      have := hmass v he
      exact Nat.add_left_cancel (this.symm.trans h.1))
    rw [sum_eq_single v]
    · simp [he]
    · intro w _ hw
      split
      next h' =>
        exfalso
        apply hw
        funext i
        have h₁ := congrFun h' i
        have h₂ := congrFun he i
        omega
      next => rfl
    · exact fun hn => (hn hmem).elim
  next h =>
    apply sum_eq_zero
    intro w hw
    split
    next he =>
      exfalso
      apply h
      refine ⟨by rw [← (mem_monomials _).mp hw]; exact hmass w he,?_⟩
      intro i
      have hi := congrFun he i
      dsimp only [Function.comp_apply] at hi
      omega
    next => rfl

theorem timesH_numerator (j : ℕ) (l m : Shape d) :
    timesH j (numerator m) (shifted l) = horizontalTerm j l m := by
  unfold timesH numerator horizontalTerm
  rw [sum_comm]
  simp_rw [horizontal_sum]
  by_cases h : mass l = mass m + j <;> simp [h]

theorem width_obstruction (j : ℕ) (l : Shape d) (hl : Antitone l) (hj : l 0 < j)
    (S : Finset (Shape d)) (hS : ∀ m ∈ S, Antitone m) (c : Shape d → ℤ) :
    timesH j (fun p => ∑ m ∈ S, c m * numerator m p) (shifted l) = 0 := by
  unfold timesH
  rw [sum_comm]
  refine sum_eq_zero fun m hm => ?_
  rw [← mul_sum]
  exact (congrArg (c m * ·) ((timesH_numerator j l m).trans
    (horizontal_zero hl (hS m hm) hj))).trans (mul_zero _)

/-- In particular, this applies to an actual multiset character, with
no expansion supplied by the caller. -/
theorem timesH_plethysm_zero (j a b : ℕ) (l : Shape d) (hl : Antitone l) (hj : l 0 < j) :
    timesH j (cleared a b) (shifted l) = 0 := by
  obtain ⟨S,c,h⟩ := schur_exists a b d
  rw [show cleared (d:=d) a b = _ from funext h.2.2]
  exact width_obstruction j l hl hj S (fun m hm => (h.1 m hm).1) c

end
end FixedRank
