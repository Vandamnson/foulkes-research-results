import Mathlib.Data.Nat.Sqrt
import Mathlib.Tactic.Linarith

/-! The extra width t is absorbed by the correction g. The inequality
16t ≤ D keeps the size of that correction below the available slack. -/
namespace FixedRank.WiderStrip

theorem fill {n s t : ℕ} (hs : s ≤ n+t) (hn : n ≤ 3*s)
    (hs0 : 10000 ≤ s) (ht : 1000000*t^2 ≤ n) :
    ∃ D m u g i j k : ℕ, 10 ≤ D ∧ s ≤ 100*D^2 ∧ 6*D ≤ m ∧ m ≤ 8*D ∧
      16*t ≤ D ∧ m*D ≥ 3*u+2*g ∧ m*D < 3*u+2*g+D ∧
      m + i*3 + j*3 + k*2 = n ∧ u+g+i*2+j*4+k*2 = n+t ∧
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
  have htd : 16*t ≤ D := by
    apply Nat.le_sqrt.mpr
    rw [Nat.mul_mul_mul_comm 16 t 16 t,← sq t]
    omega
  clear ht hn
  let k := (n-s)/2
  let g := n+t-s-2*k
  have hg : g ≤ t+1 := by omega
  have hk : g+2*k+s = n+t := by omega
  let m := 6*D + (n-2*k)%3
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
  let N := (n-2*k)/3-2*D
  let R := (s-u)/2
  have hN : m+3*N+2*k = n := by omega
  have hR : u+2*R = s := by omega
  have hNR : N ≤ R := by omega
  have hRN : R ≤ 2*N := by omega
  exact ⟨D,m,u,g,2*N-R,R-N,k,hD,hhi,hm,hm',htd,hu,by omega,by omega,
    by omega,by omega,by omega,by omega⟩

end FixedRank.WiderStrip
