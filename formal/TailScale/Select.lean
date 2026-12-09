import TailScale.Balance

/-! Select a smaller scale for the depleted row and a larger
one in all the other directions. All choices use natural division. -/
namespace FixedRank.TailScale
open Finset
variable {d : ℕ}

def tune (v : Slot (d+1)) (H K q : ℕ) : Slot (d+1) :=
  Fin.cons (v 0 / H / K + 1) (fun i : Fin d => q*(v i.succ / H + 1))

theorem tune_pos {q : ℕ} (hq : 0 < q) (v : Slot (d+1)) (H K : ℕ) :
    ∀ i, 0 < tune v H K q i := by
  intro i
  cases i using Fin.cases with
  | zero => simp [tune]
  | succ i => simp only [tune,Fin.cons_succ]; positivity

theorem round_up (x : ℕ) {H : ℕ} (hh : 0 < H) : x ≤ H*(x/H+1) := by
  rw [Nat.mul_add,Nat.mul_one]
  have := Nat.div_add_mod x H
  have := Nat.mod_lt x hh
  omega

theorem tune_price {q K H t : ℕ} {v : Slot (d+1)} (hh : 0 < H) (hk : 0 < K)
    (ht : K*q*t ≤ v 0) :
    ∀ i, q*(Fin.cons t (fun j : Fin d => v j.succ) : Slot (d+1)) i ≤ H*tune v H K q i := by
  intro i
  cases i using Fin.cases with
  | zero =>
    simp only [tune,Fin.cons_zero]
    apply Nat.le_of_mul_le_mul_left _ hk
    calc
      K*(q*t) = K*q*t := by ring
      _ ≤ v 0 := ht
      _ ≤ (H*K)*(v 0 / (H*K)+1) := round_up _ (by positivity)
      _ = _ := by rw [Nat.div_div_eq_div_mul]; ring
  | succ i =>
    simp only [tune,Fin.cons_succ]
    exact (Nat.mul_le_mul_left q (round_up (v i.succ) hh)).trans_eq (by ring)

theorem tune_size {q K H : ℕ} {v : Slot (d+1)} (hh : 0 < H) (hk : K*H ≤ v 0) :
    K * (∏ i, (tune v H K q i + 1)) ≤ 3*(q+1)^d * size v H := by
  have hfirst : K*(v 0/H/K+1+1) ≤ 3*(v 0/H+1) := by
    have h₁ : K ≤ v 0/H := (Nat.le_div_iff_mul_le hh).mpr hk
    have h₂ := Nat.mul_div_le (v 0/H) K
    rw [Nat.mul_add,Nat.mul_add,Nat.mul_one]
    omega
  have hlast : ∏ i : Fin d, (q*(v i.succ/H+1)+1) ≤
      (q+1)^d * ∏ i : Fin d, (v i.succ/H+1) := by
    have h : ∏ _i : Fin d, (q+1) = (q+1)^d := by simp
    rw [← h,← prod_mul_distrib]
    exact prod_le_prod₀ (fun _ _ => Nat.zero_le _) fun i _ => by
      rw [Nat.add_mul,Nat.one_mul]
      exact Nat.add_le_add_left (Nat.succ_pos _) _
  rw [Fin.prod_univ_succ,size,Fin.prod_univ_succ]
  simp only [tune,Fin.cons_zero,Fin.cons_succ]
  rw [← Nat.mul_assoc]
  exact (Nat.mul_le_mul hfirst hlast).trans_eq (by ring)

end FixedRank.TailScale
