import Layers.OversizeSplit
import Mathlib.Order.Interval.Finset.Nat

/-! An oversize letter fixes the first coordinate of the remaining
core, with no interlacing test left on the lower-rank coefficient. -/
namespace FixedRank.Layers
open Finset
noncomputable section
variable {d a b : ℕ}

def oversizeLayer (j : ℕ) (μ : Shape (d+1)) : ℤ :=
  ∑ s : Core (mass μ) (mass μ) (d+2),
    if s.val.sum 0 + j = μ 0 then weightTerm (tail μ) (tail s.val.sum) else 0

theorem weightTerm_mass (μ y : Shape d) (h : weightTerm μ y ≠ 0) : mass y = mass μ := by
  unfold weightTerm at h
  obtain ⟨σ, _, hs⟩ := exists_ne_zero_of_sum_ne_zero h
  have he : ∀ i, (y i : ℤ) = shifted μ i + (σ i).val := by
    by_contra hn
    rw [ite_eq_right hn] at hs
    exact hs rfl
  have hh := sum_congr (s₁ := univ) rfl (fun i _ => he i)
  rw [sum_add_distrib, Equiv.sum_comp σ (fun i => (i.val : ℤ))] at hh
  simp only [shifted,sum_sub_distrib] at hh
  unfold mass
  rw [← Nat.cast_sum, ← Nat.cast_sum] at hh
  omega

private theorem below_head (μ y : Shape (d+1)) (hl : Antitone μ)
    (hu : mass y + tail μ 0 ≤ mass μ) (h : belowTerm μ y ≠ 0) : y 0 ≤ μ 0 := by
  let x : Exponent (d+1) := fun i => (y i : ℤ) + i.val - μ i
  have hx (σ : Equiv.Perm (Fin (d+2))) :
      (∀ i, (y i : ℤ) ≤ shifted μ i + (σ i).val) ↔
        ∀ i, x i ≤ ((σ i).val : ℤ) := by
    apply forall_congr'
    intro i
    simp only [x, shifted]
    omega
  unfold belowTerm at h
  simp only [hx] at h
  rw [Series.clipped_det] at h
  obtain ⟨σ, _, hs⟩ := exists_ne_zero_of_sum_ne_zero h
  have he : ∀ i, (x i).toNat = (σ i).val := by
    by_contra hn
    rw [ite_eq_right hn] at hs
    exact hs rfl
  obtain ⟨r,hr⟩ := σ.surjective 0
  have hpt (i : Fin (d+2)) :
      x i = ((σ i).val : ℤ) + if i = r then x r else 0 := by
    by_cases hi : i = r
    · subst i
      simp [hr]
    · have hn : σ i ≠ 0 := fun h' => hi (σ.injective (h'.trans hr.symm))
      have hp : (σ i).val ≠ 0 := fun eq => hn (Fin.ext eq)
      have hv := he i
      rw [ite_eq_right hi]
      omega
  have heq := sum_congr (s₁ := univ) rfl (fun i _ => hpt i)
  rw [sum_add_distrib, Equiv.sum_comp σ (fun i => (i.val : ℤ)), sum_ite_eq' univ r] at heq
  simp only [mem_univ,ite_true] at heq
  have hdef : x r = (mass y : ℤ) - mass μ := by
    have hh : ∑ i, x i = (mass y : ℤ) + (∑ i : Fin (d+2), (i.val : ℤ)) - mass μ := by
      simp only [x,mass,Nat.cast_sum,sum_sub_distrib,sum_add_distrib]
    rw [hh, add_comm (mass y : ℤ),add_sub_assoc] at heq
    exact (add_left_cancel heq).symm
  cases r using Fin.cases with
  | zero =>
    simp only [x, Fin.val_zero] at hdef
    omega
  | succ i =>
    have hi : μ i.succ ≤ tail μ 0 := hl (Fin.succ_le_succ_iff.mpr (Fin.zero_le i))
    simp only [x,Fin.val_succ] at hdef
    omega

theorem belowTerm_long (μ y : Shape (d+1)) (hl : Antitone μ)
    (hu : mass y + tail μ 0 ≤ mass μ) :
    belowTerm μ y = weightTerm (tail μ) (tail y) := by
  by_cases h0 : y 0 ≤ μ 0
  · unfold belowTerm weightTerm
    rw [← Series.tail_kernel]
    refine sum_congr rfl fun σ _ => ?_
    have he : (∀ i, (y i : ℤ) ≤ shifted μ i + (σ i).val) ↔
        ∀ i, (tail y i : ℤ) ≤ tailArg (shifted (tail μ)) σ i := by
      constructor
      · intro h i
        have hi := h i.succ
        simp only [shifted,Fin.val_succ] at hi
        simp only [tailArg,shifted,tail]
        omega
      · intro h i
        cases i using Fin.cases with
        | zero =>
          simp only [shifted,Fin.val_zero]
          omega
        | succ i =>
          have hi := h i
          simp only [tailArg,shifted,tail] at hi
          simp only [shifted,Fin.val_succ]
          omega
    simp only [he]
  · have hb : belowTerm μ y = 0 := by
      by_contra hn
      exact h0 (below_head μ y hl hu hn)
    rw [hb]
    symm
    by_contra hn
    have he := weightTerm_mass _ _ hn
    have hy := mass_tail y
    have hm := mass_tail μ
    omega

private theorem oversize_point (μ y : Shape (d+1)) (hl : Antitone μ)
    (hu : tail μ 0 ≤ a+1) :
    (if a + mass y < mass μ ∧ mass μ ≤ b + mass y then belowTerm μ y else 0) =
      ∑ j ∈ Ioc a b, if y 0 + j = μ 0 then weightTerm (tail μ) (tail y) else 0 := by
  have hy := mass_tail y
  have hm := mass_tail μ
  by_cases hw : a + mass y < mass μ ∧ mass μ ≤ b + mass y
  · rw [ite_eq_left hw, belowTerm_long μ y hl (by omega)]
    by_cases hz : weightTerm (tail μ) (tail y) = 0
    · simp [hz]
    have he := weightTerm_mass _ _ hz
    have hj : μ 0 - y 0 ∈ Ioc a b := mem_Ioc.mpr (by omega)
    rw [sum_eq_single_of_mem (μ 0 - y 0) hj, ite_eq_left (show y 0 + (μ 0 - y 0) = μ 0 by omega)]
    intro j _ hj'
    exact ite_eq_right (by omega)
  · rw [ite_eq_right hw]
    symm
    refine sum_eq_zero fun j hj => ?_
    obtain ⟨ha,hb⟩ := mem_Ioc.mp hj
    by_cases he : y 0 + j = μ 0
    · rw [ite_eq_left he]
      by_contra hn
      have := weightTerm_mass _ _ hn
      omega
    · exact ite_eq_right he

/-- The larger inner cutoff adds exactly the one-oversize-letter layers. -/
theorem fullSum_sub (ha : 1 ≤ a) (hab : a ≤ b) (μ : Shape (d+1)) (hl : Antitone μ)
    (ht : mass μ ≤ 2*a+1) (hu : tail μ 0 ≤ a+1) :
    fullSum b μ - fullSum a μ = ∑ j ∈ Ioc a b, oversizeLayer j μ := by
  rw [fullSum_split ha hab μ ht]
  unfold oversizeLayer
  conv_rhs => rw [sum_comm]
  exact sum_congr rfl fun s _ => oversize_point μ s.val.sum hl hu

end
end FixedRank.Layers
