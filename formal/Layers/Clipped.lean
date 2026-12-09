import Layers.Formula

/-! Each reduced configuration contributes 0, 1 or −1. Its thresholds,
clipped below at zero, must be the list of values of a permutation. -/
namespace FixedRank.Layers
open Finset
variable {a b d : ℕ} {l : Shape d} {s : Multiset (Slot d)}
    {σ : Equiv.Perm (Fin (d+1))}

def bounds (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) : Exponent d :=
  Fin.cons ((mass (tail l) : ℤ) + s.card - a - mass s.sum)
    (fun i => (s.sum i : ℤ) + i.succ.val - l i.succ)

theorem bounds_zero (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) :
    bounds a l s 0 = (mass (tail l) : ℤ) + s.card - a - mass s.sum := by simp [bounds]

theorem bounds_succ (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) (i : Fin d) :
    bounds a l s i.succ = (s.sum i : ℤ) + i.succ.val - l i.succ := by simp [bounds]

def Hit (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) (σ : Equiv.Perm (Fin (d+1))) :=
  ∀ i, (bounds a l s i).toNat = (σ i).val

instance hitDec (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) (σ : Equiv.Perm (Fin (d+1))) :
    Decidable (Hit a l s σ) := by unfold Hit; infer_instance

theorem accepts_iff :
    Accepts a l σ s ↔ ∀ i, bounds a l s i ≤ ((σ i).val : ℤ) := by
  constructor
  · intro h i
    cases i using Fin.cases with
    | zero =>
      rw [bounds_zero]
      have := h.1
      omega
    | succ i =>
      rw [bounds_succ]
      have := h.2 i
      omega
  · intro h
    constructor
    · have h0 := h 0
      rw [bounds_zero] at h0
      omega
    · intro i
      have hi := h i.succ
      rw [bounds_succ] at hi
      omega

theorem contribution_det (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) :
    contribution a l s = ∑ σ : Equiv.Perm (Fin (d+1)),
      if Hit a l s σ then (Equiv.Perm.sign σ : ℤ) else 0 := by
  unfold contribution Hit
  simp only [accepts_iff]
  exact Series.clipped_det _

theorem Hit.unique {ρ : Equiv.Perm (Fin (d+1))} (h : Hit a l s σ) (h' : Hit a l s ρ) :
    σ = ρ := Equiv.ext fun i => Fin.ext ((h i).symm.trans (h' i))

theorem Hit.value (h : Hit a l s σ) : contribution a l s = (Equiv.Perm.sign σ : ℤ) := by
  rw [contribution_det, sum_eq_single_of_mem σ (mem_univ σ), ite_eq_left h]
  intro ρ _ hρ
  exact ite_eq_right (fun he => hρ (he.unique h))

theorem bounds_sum (a : ℕ) (l : Shape d) (s : Multiset (Slot d)) :
    ∑ i, bounds a l s i = (∑ i : Fin (d+1), (i.val : ℤ)) + s.card - a := by
  rw [Fin.sum_univ_succ,Fin.sum_univ_succ (fun i : Fin (d+1) => (i.val : ℤ)),bounds_zero]
  simp only [bounds_succ,Finset.sum_sub_distrib,Finset.sum_add_distrib,Fin.val_zero,
    Nat.cast_zero,mass,tail,Nat.cast_sum]
  omega

theorem Hit.at_zero (h : Hit a l s σ) {i : Fin (d+1)} (hi : σ i = 0) :
    bounds a l s i = (s.card : ℤ) - a := by
  have hpt (j : Fin (d+1)) : bounds a l s j = ((σ j).val : ℤ) +
      if j = i then bounds a l s i else 0 := by
    by_cases he : j = i
    · subst j
      simp [hi]
    · have hne : σ j ≠ 0 := fun hj => he (σ.injective (hj.trans hi.symm))
      have hval := h j
      have hpos : (σ j).val ≠ 0 := fun eq => hne (Fin.ext eq)
      rw [ite_eq_right he]
      omega
  have he := Finset.sum_congr (s₁:=univ) rfl (fun j _ => hpt j)
  rw [bounds_sum,sum_add_distrib,Equiv.sum_comp σ (fun j => (j.val : ℤ)),
    Finset.sum_ite_eq' univ i] at he
  simp only [mem_univ,ite_true] at he
  omega

theorem Hit.pos (h : Hit a l s σ) {i : Fin (d+1)} (hi : σ i ≠ 0) :
    bounds a l s i = ((σ i).val : ℤ) := by
  have := h i
  have hpos : (σ i).val ≠ 0 := fun eq => hi (Fin.ext eq)
  omega

theorem Hit.full_mass (h : Hit a l s σ) (hi : σ 0 = 0) : mass s.sum = mass (tail l) := by
  have hh := h.at_zero hi
  rw [bounds_zero] at hh
  omega

theorem Hit.boundary (h : Hit a l s σ) (hi : σ 0 ≠ 0) :
    a + mass s.sum + (σ 0).val = mass (tail l) + s.card := by
  have hh := h.pos hi
  rw [bounds_zero] at hh
  omega

end FixedRank.Layers
