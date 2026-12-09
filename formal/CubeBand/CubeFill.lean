import Mathlib.Tactic.Linarith

/-! Reserve the cubic seed first, then match the two remaining
congruences using a block of degree D. The final block counts are
the nonnegative integer solution of two linear equations. -/
namespace FixedRank.CubeBand

theorem fill {L D n t s : ℕ} (hD : 10 ≤ D) (hDL : D ≤ L) (hL : 10 ≤ L)
    (hs : 1000*L^3 ≤ s) (hsn : s ≤ n+t) (ht : 100*t ≤ s) :
    let M := 2*L^2*(4*L+1)
    ∃ m u g i j k : ℕ, 6*D ≤ m ∧ m ≤ 8*D ∧
      3*u+2*g ≤ m*D ∧ m*D < 3*u+2*g+D ∧ m*D ≤ 6*u ∧
      D ≤ n+t ∧ 3*M ≤ n+t ∧
      (3+2*L^2)+m+i*3+j*3+k*2 = n ∧
      4*M+(u+g)+i*2+j*4+k*2 = n+t ∧
      4*M+u+i*2+j*4 = s := by
  intro M
  have hL2 : 10*L ≤ L^2 := by rw [sq]; exact Nat.mul_le_mul_right _ hL
  have hL3 : 10*L^2 ≤ L^3 := by
    rw [pow_succ L 2,Nat.mul_comm 10]
    exact Nat.mul_le_mul_left _ hL
  have hM : M = 8*L^3 + 2*L^2 := by
    unfold M
    rw [Nat.mul_add,Nat.mul_one,Nat.mul_mul_mul_comm 2 (L^2) 4 L,pow_succ L 2]
  have hD2 : 10*D ≤ D^2 := by rw [sq]; exact Nat.mul_le_mul_right _ hD
  have hDL2 : D^2 ≤ L^2 := Nat.pow_le_pow_left hDL 2
  let k := (n+t-s)/2
  let g := n+t-s-2*k
  have hg : g ≤ 1 := by omega
  have hk : g+2*k+s = n+t := by omega
  let N := n-2*k-(3+2*L^2)
  let R := s-4*M
  have hN : N+(3+2*L^2)+2*k = n := by omega
  have hR : R+4*M = s := by omega
  let m := 6*D+N%3
  have hm : 6*D ≤ m := by omega
  have hm' : m ≤ 8*D := by omega
  have hmD : 6*D^2 ≤ m*D := by
    rw [sq,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ hm
  have hmD' : m*D ≤ 8*D^2 := by
    rw [sq,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ hm'
  let u := R%2+2*((m*D-2*g-3*(R%2))/6)
  have hu : 3*u+2*g ≤ m*D := by omega
  have hu' : m*D < 3*u+2*g+6 := by omega
  let B := (N-m)/3
  let C := (R-u)/2
  have hB : m+3*B = N := by omega
  have hC : u+2*C = R := by omega
  have hBC : B ≤ C := by omega
  have hCB : C ≤ 2*B := by omega
  exact ⟨m,u,g,2*B-C,C-B,k,hm,hm',hu,by omega,by omega,by omega,
    by omega,by omega,by omega,by omega⟩

end FixedRank.CubeBand
