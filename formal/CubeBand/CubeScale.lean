import Mathlib.Data.Nat.Find

/-! Choose the first integer whose successor crosses the prescribed
cubic threshold. Consecutive positive cubes differ by a factor of at
most eight, so the same choice also gives the upper bound. -/
namespace FixedRank.CubeBand

theorem scale (N : ℕ) :
    ∃ S : ℕ, ∀ s : ℕ, S ≤ s → ∃ L : ℕ, N ≤ L ∧ 1000*L^3 ≤ s ∧ s ≤ 10000*L^3 := by
  refine ⟨1000*(N+1)^3,?_⟩
  intro s hs
  have hex : ∃ L : ℕ, s < 1000*(L+1)^3 := by
    refine ⟨s,?_⟩
    have h := Nat.le_self_pow (by decide : 3 ≠ 0) (s+1)
    omega
  let L := Nat.find hex
  have hL : s < 1000*(L+1)^3 := Nat.find_spec hex
  have hN : N < L := by
    by_contra hn
    have h := Nat.pow_le_pow_left (show L+1 ≤ N+1 by omega) 3
    omega
  have hprev : ¬ s < 1000*(L-1+1)^3 :=
    Nat.find_min hex (show L-1 < L by omega)
  rw [Nat.sub_add_cancel (by omega : 1 ≤ L)] at hprev
  refine ⟨L,Nat.le_of_lt hN,by omega,?_⟩
  have h := Nat.pow_le_pow_left (show L+1 ≤ 2*L by omega) 3
  rw [Nat.mul_pow,show (2:ℕ)^3 = 8 by decide] at h
  omega

end FixedRank.CubeBand
