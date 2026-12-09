import Layers.TwoTerms
import Boundary.Support

/-! The two-term formula depends locally on the number of slots.
No bound on their total mass is needed. -/
namespace FixedRank.Errors
open Layers Equiv.Perm Finset

variable {d n : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}
  {ρ : Equiv.Perm (Fin (d+2))} {σ : Equiv.Perm (Fin (d+3))}

theorem hit_cross_card (hcard : s.card ≤ n) :
    Hit n l s (cross ρ) ↔ Charged n l s ρ := by
  constructor
  · intro h
    constructor
    · have he := h.at_zero (i:=(0 : Fin (d+2)).succ) (cross_one ρ)
      rw [bounds_succ,Fin.succ_zero_eq_one,Fin.val_one] at he
      omega
    · intro i
      have he := h.pos (i:=i.succ.succ) (by rw [cross_later]; exact Fin.succ_ne_zero _)
      rw [bounds_succ,cross_later,Fin.val_succ (ρ i.succ),Fin.val_succ i.succ] at he
      omega
  · intro h i
    cases i using Fin.cases with
    | zero =>
      rw [bounds_zero,cross_zero,Fin.val_succ]
      have := h.total
      omega
    | succ i =>
      rw [bounds_succ]
      cases i using Fin.cases with
      | zero =>
        rw [Fin.succ_zero_eq_one,cross_one,Fin.val_zero,Fin.val_one]
        have := h.1
        omega
      | succ i =>
        rw [cross_later,Fin.val_succ (ρ i.succ),Fin.val_succ i.succ]
        have := h.2 i
        omega

theorem late_card (h : Hit n l s σ) (hl : Antitone l)
    (h0 : σ 0 ≠ 0) (h1 : σ 1 ≠ 0) : n+2 ≤ s.card + l 2 := by
  obtain ⟨r,hr⟩ := σ.surjective 0
  cases r using Fin.cases with
  | zero => exact (h0 hr).elim
  | succ i =>
    have hi : i ≠ 0 := by
      intro hz
      subst i
      exact h1 hr
    have hne : i.val ≠ 0 := fun eq => hi (Fin.ext eq)
    have he := h.at_zero hr
    rw [bounds_succ,Fin.val_succ] at he
    have hv : l i.succ ≤ l 2 := hl (show (2 : Fin (d+3)) ≤ i.succ by
      change (2 : Fin (d+3)).val ≤ i.succ.val
      change 2 ≤ i.val + 1
      omega)
    omega

private theorem nonfull_local (hl : Antitone l) (hc : s.card + l 2 ≤ n+1)
    (hcard : s.card ≤ n) (hne : mass s.sum ≠ mass (tail l)) :
    contribution n l s = -chargeSum n l s := by
  let e := (decomposeFin' (n:=d+1)).symm.trans
    (Equiv.mulRight (Equiv.swap (0 : Fin (d+3)) 1))
  rw [contribution_det, ← Equiv.sum_comp e, Fintype.sum_prod_type, sum_eq_single 0]
  · unfold chargeSum
    rw [← sum_neg_distrib]
    apply sum_congr rfl
    intro ρ _
    change (if Hit n l s (cross ρ) then (sign (cross ρ) : ℤ) else 0) = _
    simp only [hit_cross_card hcard, cross_sign]
    split <;> simp
  · intro i _ hi
    apply sum_eq_zero
    intro ρ _
    apply ite_eq_right
    intro hh
    have hn : e (i,ρ) 0 ≠ 0 := fun h => hne (hh.full_mass h)
    have hz : e (i,ρ) 1 = 0 := by
      by_contra h1
      have := late_card hh hl hn h1
      omega
    apply hi
    simpa only [e,Equiv.trans_apply,decomposeFin'_symm,Equiv.coe_mulRight,
      mul_apply,Equiv.swap_apply_right,decomposeFin'Symm_zero] using hz
  · simp

theorem local_exact (hl : Antitone l) (hc : s.card + l 2 ≤ n+1) (hcard : s.card ≤ n) :
    contribution n l s = weightTerm (tail l) s.sum - chargeSum n l s := by
  by_cases he : mass s.sum = mass (tail l)
  · have hz : chargeSum n l s = 0 := by
      apply sum_eq_zero
      intro ρ _
      apply ite_eq_right
      intro h
      have := h.total
      omega
    rw [hz,sub_zero]
    exact contribution_full l s (by omega)
  · rw [weightTerm_zero _ _ he,zero_sub]
    exact nonfull_local hl hc hcard he

end FixedRank.Errors
