import Layers.Clipped

/-! In the stable interior a surviving term either has full mass or
has its unique clipped value at the second position. -/
namespace FixedRank.Layers
variable {d a b : ℕ} {l : Shape (d+2)}
  {s : Core b (mass (tail l)) (d+2)} {σ : Equiv.Perm (Fin (d+3))}

theorem Hit.small_card (h : Hit a l s.val σ) (h0 : σ 0 ≠ 0) :
    s.val.card + a + (σ 0).val ≤ mass (tail l) := by
  have hm := core_size (s:=s.val) (fun v hv => (s.property.2 v hv).1)
  have he := h.boundary h0
  omega

theorem Hit.late_zero (h : Hit a l s.val σ) (h0 : σ 0 ≠ 0) (hl : Antitone l)
    (i : Fin (d+2)) (hi : σ i.succ = 0) (hi' : 1 ≤ i.val) :
    2*a + (σ 0).val + i.succ.val ≤ mass (tail l) + l 2 := by
  have he := h.at_zero hi
  rw [bounds_succ] at he
  have hc := Hit.small_card (s:=s) h h0
  have hv : l i.succ ≤ l 2 := hl (show (2 : Fin (d+3)) ≤ i.succ by
    change (2 : Fin (d+3)).val ≤ i.succ.val
    change 2 ≤ i.val + 1
    omega)
  omega

theorem Hit.interior (h : Hit a l s.val σ) (h0 : σ 0 ≠ 0) (hl : Antitone l)
    (ht : mass (tail l) + l 2 ≤ 2*a+2) : σ 1 = 0 := by
  obtain ⟨r,hr⟩ := σ.surjective 0
  cases r using Fin.cases with
  | zero => exact (h0 hr).elim
  | succ i =>
    by_cases hi : i = 0
    · subst i
      exact hr
    · have hpos : (σ 0).val ≠ 0 := fun eq => h0 (Fin.ext eq)
      have hne : i.val ≠ 0 := fun eq => hi (Fin.ext eq)
      have := Hit.late_zero (s:=s) h h0 hl i hr (by omega)
      rw [Fin.val_succ] at this
      omega

theorem Hit.boundary_charge (h : Hit a l s.val σ) (h1 : σ 1 = 0) :
    s.val.sum 0 + a + 1 = l 1 + s.val.card := by
  have he := h.at_zero (i:=(0 : Fin (d+2)).succ) h1
  rw [bounds_succ] at he
  change (s.val.sum 0 : ℤ) + 1 - l 1 = (s.val.card : ℤ) - a at he
  omega

theorem Hit.late_equality (h : Hit a l s.val σ) (h0 : σ 0 ≠ 0) (hl : Antitone l)
    (ht : mass (tail l) + l 2 = 2*a+3) (h1 : σ 1 ≠ 0) :
    σ 2 = 0 ∧ (σ 0).val = 1 ∧ mass s.val.sum = 2*s.val.card := by
  obtain ⟨r,hr⟩ := σ.surjective 0
  cases r using Fin.cases with
  | zero => exact (h0 hr).elim
  | succ i =>
    have hi : i ≠ 0 := by
      intro hz
      subst i
      exact h1 hr
    have hpos : (σ 0).val ≠ 0 := fun eq => h0 (Fin.ext eq)
    have hne : i.val ≠ 0 := fun eq => hi (Fin.ext eq)
    have hh := Hit.late_zero (s:=s) h h0 hl i hr (by omega)
    have he := h.at_zero hr
    rw [bounds_succ] at he
    have hm := core_size (s:=s.val) (fun v hv => (s.property.2 v hv).1)
    have hc := h.boundary h0
    have hi2 : i.succ = (2 : Fin (d+3)) := by
      apply Fin.ext
      change i.val + 1 = 2
      rw [Fin.val_succ] at hh
      omega
    rw [hi2] at hr he
    rw [show (2 : Fin (d+3)).val = 2 by rfl] at he
    exact ⟨hr,by omega,by omega⟩

end FixedRank.Layers
