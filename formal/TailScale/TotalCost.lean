import TailScale.Budget
import TailScale.Growth
import TailScale.Absorb

/-! For every target bit density 1/C there is a positive linear
width in which the total cost is below 2^(H/C), provided a second
tail coordinate has at least a fixed positive fraction of n. -/
namespace FixedRank.TailScale
open Finset ManyEuler
variable {d : ℕ}

theorem sum_cost {n t : ℕ} {l : Shape (d+1)} (hr : tail l 0 = n+t)
    (hn : 0 < n) {D : Slot (d+1)} (hd : ∀ i, 0 < D i) :
    (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℝ)) ≤
      ((t+1:ℕ):ℝ)*((n:ℝ)*Real.exp (charge D (Fin.cons t (fun i : Fin d => tail l i.succ)) +
        4*(volume D-1))) := by
  have hc : t+1 = (Ioc (n-1) (n+t)).card := by rw [Nat.card_Ioc]; omega
  have h : (n:ℝ) = ((n-1:ℕ):ℝ)+1 := by exact_mod_cast (show n=n-1+1 by omega)
  rw [hc,h,← nsmul_eq_mul,← sum_const]
  refine sum_le_sum fun k hk => ?_
  obtain ⟨h₁,h₂⟩ := mem_Ioc.mp hk
  exact ManyEuler.cap hd (by omega) (by omega)

theorem total_cost (d K C : ℕ) (hc : 0 < C) :
    ∃ A N : ℕ, 0 < A ∧ ∀ (n t H : ℕ) (l : Shape (d+1)) (j : Fin (d+1)),
    N ≤ n → A*t ≤ n → tail l 0 = n+t → (∀ i, tail l i ≤ 2*n) →
    0 ≠ j → n ≤ K*tail l j → 0 < H → H ≤ size (tail l) H →
    size (tail l) (H+1) < H+1 →
    (∑ k ∈ Ioc (n-1) (n+t), (CapSlice.cost (n-1) k l : ℤ)) < (2:ℤ)^(H/C) := by
  obtain ⟨A,ha,hA⟩ := budget d (16*C) (by positivity)
  let P := A+C+6*(16*C)^3+2
  obtain ⟨N,hN⟩ := growth (d+1) K P
  refine ⟨A,N+1,ha,?_⟩
  intro n t H l j hn ht hr hu hj hs hh hlo hhi
  have hn' : n ≤ tail l 0 := by omega
  obtain ⟨hp,hpn,hph⟩ := hN n H (tail l) 0 j (by omega) hu hj hn' hs hh hlo hhi
  have hv := (size_step (tail l) hh).trans (Nat.mul_le_mul_left _ (Nat.le_of_lt_succ hhi))
  have h₁ := (Nat.mul_le_mul_right H (show A ≤ P by unfold P; omega)).trans hpn
  have h₂ := (Nat.mul_le_mul_right n (show 2 ≤ P by unfold P; omega)).trans hph
  obtain ⟨D,hd,he⟩ := hA (tail l) H t hh hv (h₁.trans hn') (ht.trans hn')
  have h₃ := (Nat.le_mul_of_pos_left t ha).trans ht
  have h := (sum_cost hr (by omega) hd).trans_lt
    (dominates hc (by unfold P at hp; omega) (by unfold P at hp; omega)
      (by omega) (by omega) he)
  exact_mod_cast h

end FixedRank.TailScale
