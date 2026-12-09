import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith

/-! Choose the parity correction for n-s first. Adjust m modulo
three and u modulo two so the remaining two block counts are integral. -/
namespace FixedRank.FirstStrip

theorem fill {n s : ℕ} (hs : s ≤ n) (hs0 : 10000 ≤ s) :
    ∃ D m u g i j k : ℕ, 10 ≤ D ∧ s ≤ 100*D^2 ∧ 6*D ≤ m ∧ m ≤ 8*D ∧
      g ≤ 1 ∧ m*D ≥ 3*u+2*g ∧ m*D < 3*u+2*g+D ∧
      m + i*3 + j*3 + k*2 = n ∧ u+g+i*2+j*4+k*2 = n ∧
      u+i*2+j*4 = s ∧ 6*u ≥ m*D ∧ D ≤ n := by
  let D := Nat.sqrt (s/14)
  have hD : 10 ≤ D := Nat.le_sqrt.mpr (by omega)
  have hsq : 10*D ≤ D^2 := by rw [sq]; exact Nat.mul_le_mul_right _ hD
  have hlo : 14*D^2 ≤ s := by
    have h : D^2 ≤ s/14 := Nat.sqrt_le' _
    omega
  have hhi : s ≤ 100*D^2 := by
    have h : s/14 ≤ D*D+D+D := Nat.sqrt_le_add _
    rw [← sq] at h
    omega
  let g := (n-s)%2
  let k := (n-s)/2
  have hg : g ≤ 1 := by omega
  have hk : g+2*k+s = n := by omega
  let m := 6*D + (s+g)%3
  have hm : 6*D ≤ m := by omega
  have hm' : m ≤ 8*D := by omega
  have hmD : 6*D^2 ≤ m*D := by
    rw [sq,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ hm
  have hmD' : m*D ≤ 8*D^2 := by
    rw [sq,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ hm'
  let u := s%2 + 2*((m*D-2*g-3*(s%2))/6)
  have hu : 3*u+2*g ≤ m*D := by omega
  have hu' : m*D < 3*u+2*g+6 := by omega
  let N := (s+g)/3-2*D
  let R := (s-u)/2
  have hN : m+3*N = s+g := by omega
  have hR : u+2*R = s := by omega
  have hNR : N ≤ R := by omega
  have hRN : R ≤ 2*N := by omega
  exact ⟨D,m,u,g,2*N-R,R-N,k,hD,hhi,hm,hm',hg,hu,by omega,by omega,
    by omega,by omega,by omega,by omega⟩

end FixedRank.FirstStrip
