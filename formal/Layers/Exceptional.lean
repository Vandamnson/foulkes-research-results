import Layers.Interior

/-! Remove the second position when its permutation value is zero.
The transposition reverses the sign. The remaining equations are a
single charge constraint and an ordinary shifted tail weight. -/
namespace FixedRank.Layers
open Equiv.Perm Finset
noncomputable section
variable {d a b : ℕ} {l : Shape (d+2)} {s : Multiset (Slot (d+2))}
  {ρ : Equiv.Perm (Fin (d+2))}

def cross (ρ : Equiv.Perm (Fin (d+2))) : Equiv.Perm (Fin (d+3)) :=
  decomposeFin'Symm 0 ρ * Equiv.swap 0 1

theorem cross_zero (ρ : Equiv.Perm (Fin (d+2))) : cross ρ 0 = (ρ 0).succ := by
  rw [cross,mul_apply,Equiv.swap_apply_left,← Fin.succ_zero_eq_one,
    decomposeFin'Symm_succ,Fin.zero_succAbove]

theorem cross_one (ρ : Equiv.Perm (Fin (d+2))) : cross ρ 1 = 0 := by
  rw [cross,mul_apply,Equiv.swap_apply_right,decomposeFin'Symm_zero]

theorem cross_later (ρ : Equiv.Perm (Fin (d+2))) (i : Fin (d+1)) :
    cross ρ i.succ.succ = (ρ i.succ).succ := by
  have hn : i.succ.succ ≠ (1 : Fin (d+3)) := (Fin.succ_injective _).ne (Fin.succ_ne_zero i)
  rw [cross,mul_apply,Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _) hn,
    decomposeFin'Symm_succ,Fin.zero_succAbove]

theorem cross_sign (ρ : Equiv.Perm (Fin (d+2))) :
    (sign (cross ρ) : ℤ) = -(sign ρ : ℤ) := by
  rw [cross,sign_mul,sign_swap (by simp),sign_decomposeFin'Symm]
  simp

def Charged (a : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2)))
    (ρ : Equiv.Perm (Fin (d+2))) : Prop :=
  s.sum 0 + a + 1 = l 1 + s.card ∧
    ∀ i : Fin (d+1), s.sum i.succ + i.succ.val = l i.succ.succ + (ρ i.succ).val

instance chargedDec (a : ℕ) (l : Shape (d+2)) (s : Multiset (Slot (d+2)))
    (ρ : Equiv.Perm (Fin (d+2))) : Decidable (Charged a l s ρ) := by
  unfold Charged
  infer_instance

theorem Charged.total (h : Charged a l s ρ) :
    mass s.sum + a + 1 + (ρ 0).val = mass (tail l) + s.card := by
  have he := sum_congr (s₁:=univ) rfl (fun i _ => h.2 i)
  rw [sum_add_distrib,sum_add_distrib] at he
  have hp := Equiv.sum_comp ρ (fun i : Fin (d+2) => i.val)
  rw [Fin.sum_univ_succ, Fin.sum_univ_succ (fun i : Fin (d+2) => i.val)] at hp
  rw [mass_tail,mass_tail (tail l)]
  have hc := h.1
  simp only [mass,tail,Fin.succ_zero_eq_one,Fin.val_zero] at hp ⊢
  omega

theorem Charged.lt (h : Charged a l s ρ)
    (hs : ∀ v ∈ s, 2 ≤ mass v) (ht : mass (tail l) ≤ 2*a+1) :
    s.card ≤ a ∧ mass s.sum < mass (tail l) := by
  have := core_size hs
  have := h.total
  omega

theorem hit_cross_iff (hs : ∀ v ∈ s, 2 ≤ mass v) (ht : mass (tail l) ≤ 2*a+1) :
    Hit a l s (cross ρ) ↔ Charged a l s ρ := by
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
        have := (h.lt hs ht).1
        have := h.1
        omega
      | succ i =>
        rw [cross_later,Fin.val_succ (ρ i.succ),Fin.val_succ i.succ]
        have := h.2 i
        omega

theorem Charged.bounded (h : Charged a l s ρ)
    (hs : ∀ v ∈ s, 2 ≤ mass v) (ht : mass (tail l) ≤ a+b) :
    ∀ v ∈ s, mass v ≤ b := by
  intro v hv
  obtain ⟨t,he⟩ := Multiset.exists_cons_of_mem hv
  subst s
  have hm := core_size (s:=t) (fun w hw => hs w (Multiset.mem_cons_of_mem hw))
  have ht' := h.total
  rw [mass_cons,Multiset.card_cons] at ht'
  omega

end
end FixedRank.Layers
