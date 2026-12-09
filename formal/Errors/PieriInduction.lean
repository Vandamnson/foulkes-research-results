import Errors.PieriExpansion
import Errors.Peel

namespace FixedRank.Errors

open Finset Series

variable {d : ℕ}

theorem pieri_induction (P : ℕ → (Exponent d → ℤ) → Prop)
    (hzero : P 0 (numerator (0 : Shape d)))
    (hstrip : ∀ n j F, P n F → P (n + j) (timesH j F))
    (hsub : ∀ n F G, P n F → P n G → P n (F - G))
    (hsum : ∀ n (S : Finset (Shape d)), (∀ l ∈ S, P n (numerator l)) →
      P n (fun p => ∑ l ∈ S, numerator l p))
    {m : Shape d} (hm : Antitone m) : P (mass m) (numerator m) := by
  suffices key : ∀ N : ℕ, ∀ m : Shape d, Antitone m →
      mass m + (mass m - m 0) ≤ N → P (mass m) (numerator m) by
    exact key _ m hm le_rfl
  intro N
  induction N using Nat.strongRecOn with
  | _ N ih =>
    intro m hm hN
    by_cases h0 : m 0 = 0
    · have hz : m = 0 := by
        funext i
        have hi := hm (Fin.zero_le i)
        show m i = 0
        omega
      subst hz
      have hmass : mass (0 : Shape d) = 0 := by
        unfold mass
        simp
      rw [hmass]
      exact hzero
    · have hpos : 0 < m 0 := Nat.pos_of_ne_zero h0
      have hpm := peel_mass m
      have hpa := peel_anti hm
      have hpeel : P (mass (peel m)) (numerator (peel m)) :=
        ih (mass (peel m) + (mass (peel m) - peel m 0)) (by omega) (peel m) hpa le_rfl
      obtain ⟨S, hS, hexp⟩ := pieri_expansion (m 0) hpa
      have hmS : m ∈ S := (hS m).2 ⟨hm, by omega, peel_interlaces hm⟩
      have hstrip' : P (mass m) (fun p => ∑ l ∈ S, numerator l p) := by
        have h1 := hstrip _ (m 0) _ hpeel
        rw [hpm] at h1
        have h2 : timesH (m 0) (numerator (peel m)) =
            fun p => ∑ l ∈ S, numerator l p := funext hexp
        rw [h2] at h1
        exact h1
      have hrest : P (mass m) (fun p => ∑ l ∈ S.erase m, numerator l p) := by
        refine hsum _ (S.erase m) ?_
        intro l hl
        have hne := Finset.ne_of_mem_erase hl
        have hlS := Finset.mem_of_mem_erase hl
        obtain ⟨hla, hlmass, hli⟩ := (hS l).1 hlS
        have hlm : mass l = mass m := by omega
        have hlt := peel_strict hlm hne hli
        have hl0 := slot_le_mass l 0
        have hm0 := slot_le_mass m 0
        have hl := ih (mass l + (mass l - l 0)) (by omega) l hla le_rfl
        rw [hlm] at hl
        exact hl
      have heq : ((fun p => ∑ l ∈ S, numerator l p) -
          fun p => ∑ l ∈ S.erase m, numerator l p) = numerator m := by
        funext p
        have h := Finset.add_sum_erase S (fun l => numerator l p) hmS
        show (∑ l ∈ S, numerator l p) - (∑ l ∈ S.erase m, numerator l p) = numerator m p
        omega
      rw [← heq]
      exact hsub _ _ _ hstrip' hrest

end FixedRank.Errors
