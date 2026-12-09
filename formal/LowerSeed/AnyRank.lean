import LowerSeed.Pay
import CubeBand.CubeScale

/-! Choose a cubic scale after reserving the lower rows. -/
namespace FixedRank.LowerSeed
open RankLayer

theorem fraction {w C n : ℕ} (hn : 400*C^2 ≤ n) (hw : w^2 < n) :
    10*(C*(w+1)) ≤ n := by
  have h : (w+1)^2 ≤ 4*n := by nlinarith
  have he : (10*(C*(w+1)))^2 ≤ n^2 := by
    calc
      _ = (100*C^2)*(w+1)^2 := by ring
      _ ≤ (100*C^2)*(4*n) := Nat.mul_le_mul_left _ h
      _ = (400*C^2)*n := by ring
      _ ≤ _ := by rw [sq n]; exact Nat.mul_le_mul_right _ hn
  nlinarith

theorem lower (d P : ℕ) :
    ∃ N : ℕ, ∀ n t s : ℕ, ∀ v : Fin d → ℕ, Antitone v →
      N ≤ n → n ≤ 3*s → s ≤ n+t → (mass v)^2 < n → 200*t ≤ s →
      ∃ L : ℕ, P ≤ L ∧ s ≤ 20000*L^3 ∧
        2^(L^2) ≤ block n (n+t) (rows (n+t) s v) := by
  obtain ⟨C,hC⟩ := reserve d
  obtain ⟨M,hM⟩ := CubeBand.lower
  obtain ⟨S,hS⟩ := CubeBand.scale (M+P)
  refine ⟨400*C^2 + 6*S + 10,?_⟩
  intro n t s v hv hn hns hsn hw ht
  have hh := fraction (C:=C) (by omega) hw
  obtain ⟨h,hsmall,hpos⟩ := hC v hv (n+t) (by omega) (by omega)
  obtain ⟨L,hL,hlo,hhi⟩ := hS (s-h) (by omega)
  have hg := hM L (n-h) t (s-h) (by omega) hlo (by omega) (by omega)
  exact ⟨L,by omega,by omega,pay hpos (by omega) (by omega) hsn hg⟩

end FixedRank.LowerSeed
