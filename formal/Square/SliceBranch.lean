import Series.Stable

namespace FixedRank.Square
open FixedRank.Series Finset

theorem slice_branch {n d : ℕ} {F : Exponent (d+1) → ℤ} (hs : Symmetric F)
    (hn : Homogeneous n F) (t : Shape d) (ht : Antitone t) :
    ∃ S : Finset (Shape (d+1)), (∀ m, m ∈ S ↔ IsShape n 1 m) ∧
      clear (slice n F) (shifted t) =
        ∑ m ∈ S, if Branches m t then clear F (shifted m) else 0 := by
  let l : Shape (d+1) := Fin.cons (t 0 + n) t
  have hl : l = Fin.cons (t 0 + n) t := rfl
  have hl0 : l 0 = t 0 + n := by
    rw [hl, Fin.cons_zero]
  have htail : tail l = t := by
    funext i
    simp only [tail, hl, Fin.cons_succ]
  have hsplit : mass l = l 0 + mass (tail l) := Fin.sum_univ_succ l
  have hmass : mass l = n + (t 0 + mass t) := by
    rw [hsplit, hl0, htail]
    omega
  have hlA : Antitone l := by
    intro i k hik
    cases i using Fin.cases with
    | zero =>
      cases k using Fin.cases with
      | zero => exact le_rfl
      | succ k =>
        rw [hl]
        simp only [Fin.cons_succ, Fin.cons_zero]
        exact (ht (Fin.zero_le k)).trans (Nat.le_add_right _ _)
    | succ i =>
      cases k using Fin.cases with
      | zero => simp at hik
      | succ k =>
        rw [hl]
        simp only [Fin.cons_succ]
        exact ht (Fin.succ_le_succ_iff.mp hik)
  obtain ⟨S, hS, he⟩ := timesH_expansion (t 0 + mass t) l hlA F hs hn
  refine ⟨S, hS, ?_⟩
  have hsl := slice_large hn l hmass (by omega)
  rw [htail] at hsl
  rw [← hsl, he]
  refine sum_congr rfl fun m hm => ?_
  have hmm : mass m = n := ((hS m).mp hm).2.trans (mul_one n)
  have h0 := slot_le_mass m 0
  have hc : (mass l = mass m + (t 0 + mass t) ∧ Interlaces l m) ↔ Branches m t := by
    rw [interlaces_iff, htail]
    constructor
    · exact fun h => h.2.2
    · intro h
      exact ⟨by omega, by omega, h⟩
  simp only [hc]

end FixedRank.Square

