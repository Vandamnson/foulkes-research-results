import Thin.Toggle
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Order.Fin.Basic
import Mathlib.Tactic.Ring

namespace FixedRank.Thin

open Finset

theorem mass_le_of_vertical_kernel {d : ℕ} {l t : Shape d} (h : Vertical l t) :
    mass t ≤ mass l := by
  have h' : ∀ i, t i ≤ l i ∧ l i ≤ t i + 1 := h
  unfold mass
  exact Finset.sum_le_sum fun i _ => (h' i).1

theorem mass_le_of_interlaces_kernel {d : ℕ} {t m : Shape d} (h : Interlaces t m) :
    mass m ≤ mass t := by
  have h' : (∀ i, m i ≤ t i) ∧ ∀ i : Fin d, t i.succ ≤ m i.castSucc := h
  unfold mass
  exact Finset.sum_le_sum fun i _ => h'.1 i

theorem strip_kernel {d : ℕ} {R : Type*} [CommRing R] (S : Finset (Shape d)) (l m : Shape d)
    (hl : Antitone l) (hlS : l ∈ S)
    (hS : ∀ t, Vertical l t → Interlaces t m → t ∈ S) (z : R) :
    (∑ t ∈ S, if Vertical l t ∧ Interlaces t m then
        (-z) ^ (mass l - mass t) * z ^ (mass t - mass m) else 0) =
      if m = l then 1 else 0 := by
  split_ifs with hml
  · subst m
    have hVll : Vertical l l :=
      show ∀ i, l i ≤ l i ∧ l i ≤ l i + 1 from fun _ => ⟨le_rfl, Nat.le_succ _⟩
    have hIll : Interlaces l l :=
      show (∀ i, l i ≤ l i) ∧ ∀ i : Fin d, l i.succ ≤ l i.castSucc from
        ⟨fun _ => le_rfl, fun i => hl (Fin.le_def.mpr (by simp))⟩
    rw [Finset.sum_eq_single_of_mem l hlS]
    · rw [ite_eq_left (And.intro hVll hIll)]
      simp only [Nat.sub_self, pow_zero, mul_one]
    · intro t _ htl
      rw [ite_eq_right_iff]
      intro h
      have hv : ∀ i, t i ≤ l i ∧ l i ≤ t i + 1 := h.1
      have hi : (∀ i, l i ≤ t i) ∧ ∀ i : Fin d, t i.succ ≤ l i.castSucc := h.2
      exact (htl (funext fun i => le_antisymm (hv i).1 (hi.1 i))).elim
  · rw [← Finset.sum_filter]
    by_cases hex : ∃ t, Vertical l t ∧ Interlaces t m
    · obtain ⟨f, hf⟩ := toggle_exists l m hl hml hex
      have key : ∀ k j : ℕ, (-z) ^ (k + 1) * z ^ j + (-z) ^ k * z ^ (j + 1) = 0 := by
        intro k j
        rw [pow_succ, pow_succ]
        ring
      refine Finset.sum_involution (fun t _ => f t) ?_ ?_ ?_ ?_
      · intro a ha
        obtain ⟨-, hv, hi⟩ := Finset.mem_filter.1 ha
        obtain ⟨hv', hi', -, hmass⟩ := hf a hv hi
        have h1 := mass_le_of_vertical_kernel hv
        have h2 := mass_le_of_interlaces_kernel hi
        have h3 := mass_le_of_vertical_kernel hv'
        have h4 := mass_le_of_interlaces_kernel hi'
        show (-z) ^ (mass l - mass a) * z ^ (mass a - mass m) +
            (-z) ^ (mass l - mass (f a)) * z ^ (mass (f a) - mass m) = 0
        rcases hmass with h | h
        · have e1 : mass l - mass a = mass l - mass (f a) + 1 := by omega
          have e2 : mass (f a) - mass m = mass a - mass m + 1 := by omega
          rw [e1, e2]
          exact key (mass l - mass (f a)) (mass a - mass m)
        · have e1 : mass l - mass (f a) = mass l - mass a + 1 := by omega
          have e2 : mass a - mass m = mass (f a) - mass m + 1 := by omega
          rw [e1, e2]
          exact (add_comm _ _).trans (key (mass l - mass a) (mass (f a) - mass m))
      · intro a ha _ heq
        obtain ⟨-, hv, hi⟩ := Finset.mem_filter.1 ha
        obtain ⟨-, -, -, hmass⟩ := hf a hv hi
        have heq' : f a = a := heq
        rw [heq'] at hmass
        rcases hmass with h | h <;> omega
      · intro a ha
        obtain ⟨-, hv, hi⟩ := Finset.mem_filter.1 ha
        obtain ⟨hv', hi', -, -⟩ := hf a hv hi
        exact Finset.mem_filter.2 ⟨hS _ hv' hi', hv', hi'⟩
      · intro a ha
        obtain ⟨-, hv, hi⟩ := Finset.mem_filter.1 ha
        exact (hf a hv hi).2.2.1
    · exact Finset.sum_eq_zero fun t ht => (hex ⟨t, (Finset.mem_filter.1 ht).2⟩).elim

end FixedRank.Thin

