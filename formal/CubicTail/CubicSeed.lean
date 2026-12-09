import LowerSeed.AnyRank

/-! A fixed cubic bound on the mass of the further rows leaves
room for the correction before constructing the exponential family. -/
namespace FixedRank.CubicTail
open RankLayer

theorem fraction (C K : ℕ) :
    ∃ N : ℕ, ∀ n w : ℕ, N ≤ n → w^3 ≤ K*n^2 → 10*(C*(w+1)) ≤ n := by
  refine ⟨10*C + (20*C)^3*K,?_⟩
  intro n w hn hw
  by_cases hz : w = 0
  · rw [hz,zero_add,mul_one]
    omega
  have h : 10*(C*(w+1)) ≤ (20*C)*w := by
    calc
      _ ≤ 10*(C*(2*w)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (by omega))
      _ = _ := by ring
  refine h.trans ((Nat.pow_le_pow_iff_left (by decide : 3 ≠ 0)).mp ?_)
  calc
    ((20*C)*w)^3 = (20*C)^3*w^3 := Nat.mul_pow _ _ _
    _ ≤ (20*C)^3*(K*n^2) := Nat.mul_le_mul_left _ hw
    _ = ((20*C)^3*K)*n^2 := (Nat.mul_assoc _ _ _).symm
    _ ≤ n*n^2 := Nat.mul_le_mul_right _ (by omega)
    _ = n^3 := by ring

theorem lower (d K P : ℕ) :
    ∃ N : ℕ, ∀ n t s : ℕ, ∀ v : Fin d → ℕ, Antitone v →
      N ≤ n → n ≤ 3*s → s ≤ n+t → (mass v)^3 ≤ K*n^2 → 200*t ≤ s →
      ∃ L : ℕ, P ≤ L ∧ s ≤ 20000*L^3 ∧
        2^(L^2) ≤ block n (n+t) (rows (n+t) s v) := by
  obtain ⟨C,hC⟩ := LowerSeed.reserve d
  obtain ⟨T,hT⟩ := fraction C K
  obtain ⟨M,hM⟩ := CubeBand.lower
  obtain ⟨S,hS⟩ := CubeBand.scale (M+P)
  refine ⟨T + 6*S + 10,?_⟩
  intro n t s v hv hn hns hsn hw ht
  have hh := hT n (mass v) (by omega) hw
  obtain ⟨h,hsmall,hpos⟩ := hC v hv (n+t) (by omega) (by omega)
  obtain ⟨L,hL,hlo,hhi⟩ := hS (s-h) (by omega)
  have hg := hM L (n-h) t (s-h) (by omega) hlo (by omega) (by omega)
  exact ⟨L,by omega,by omega,LowerSeed.pay hpos (by omega) (by omega) hsn hg⟩

end FixedRank.CubicTail
