import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Ordered compositions with different upper bounds. The sliding-window
identity proves unimodality, including across the middle two indices.
The cap comparison has an exact integer form even when the counts vanish. -/
namespace FixedRank.OrderedCount
open Finset

def W : List ℕ → ℤ → ℕ
  | [], k => if k = 0 then 1 else 0
  | d :: c, k => ∑ j ∈ range (d+1), W c (k-j)

theorem reflect (c : List ℕ) (x : ℤ) : W c ((c.sum : ℤ) - x) = W c x := by
  induction c generalizing x with
  | nil => simp [W]
  | cons d c ih =>
    rw [List.sum_cons,Nat.cast_add,W,W,← sum_range_reflect (fun j => W c (x-j)) (d+1)]
    refine sum_congr rfl fun j hj => ?_
    have hj' := mem_range.mp hj
    rw [← ih (x - ((d+1-1-j:ℕ) : ℤ))]
    congr 1
    omega

theorem shift (d : ℕ) (c : List ℕ) (x : ℤ) :
    W (d::c) x + W c (x+1) = W (d::c) (x+1) + W c (x-d) := by
  rw [W,W,sum_range_succ _ d,sum_range_succ' _ d]
  have he (j : ℕ) : x+1 - ((j+1:ℕ) : ℤ) = x-j := by omega
  simp only [he,Nat.cast_zero,sub_zero]
  omega

theorem monotone_left {c : List ℕ} (h : ∀ x : ℤ, 2*x+1 ≤ (c.sum:ℤ) → W c x ≤ W c (x+1))
    {x y : ℤ} (hxy : x ≤ y) (hy : 2*y ≤ (c.sum:ℤ)) : W c x ≤ W c y := by
  obtain ⟨n,he⟩ : ∃ n : ℕ, y = x + n := ⟨(y-x).toNat,by omega⟩
  subst y
  clear hxy
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show x + (↑(n+1) : ℤ) = x + n + 1 by omega]
    exact (ih (by omega)).trans (h _ (by omega))

theorem unimodal (c : List ℕ) {x y : ℤ} (hxy : x ≤ y) (hs : x + y ≤ (c.sum:ℤ)) :
    W c x ≤ W c y := by
  induction c generalizing x y with
  | nil =>
    simp only [List.sum_nil,Nat.cast_zero] at hs
    unfold W
    split_ifs <;> omega
  | cons d c ih =>
    have hstep (k : ℤ) (hk : 2*k+1 ≤ ((d::c).sum:ℤ)) : W (d::c) k ≤ W (d::c) (k+1) := by
      rw [List.sum_cons,Nat.cast_add] at hk
      have h := ih (show k-d ≤ k+1 by omega) (by omega)
      have h' := shift d c k
      omega
    by_cases hy : 2*y ≤ ((d::c).sum:ℤ)
    · exact monotone_left hstep hxy hy
    · rw [← reflect (d::c) y]
      exact monotone_left hstep (by omega) (by omega)

theorem enlarge {d D : ℕ} (hd : d ≤ D) (c : List ℕ) (k : ℤ)
    (hk : 2*k ≤ (d:ℤ) + c.sum) :
    (d+1) * W (D::c) k ≤ (D+1) * W (d::c) k := by
  induction D,hd using Nat.le_induction with
  | base => exact le_rfl
  | succ D hD ih =>
    have hnew : (d+1) * W c (k-((D+1:ℕ):ℤ)) ≤ W (d::c) k := by
      calc
        _ = ∑ _i ∈ range (d+1), W c (k-((D+1:ℕ):ℤ)) := by simp
        _ ≤ _ := by
          rw [W]
          refine sum_le_sum fun i hi => ?_
          have hi' := mem_range.mp hi
          exact unimodal c (by omega) (by omega)
    have hsplit : W ((D+1)::c) k = W (D::c) k + W c (k-((D+1:ℕ):ℤ)) := by
      rw [W,W,sum_range_succ _ (D+1)]
    rw [hsplit,Nat.mul_add,Nat.succ_mul (D+1)]
    exact Nat.add_le_add ih hnew

theorem move (p c : List ℕ) (d : ℕ) (k : ℤ) :
    W (p ++ d::c) k = W (d :: (p ++ c)) k := by
  induction p generalizing k with
  | nil => rfl
  | cons x p ih =>
    simp only [List.cons_append,W,ih]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
    rw [sub_right_comm]

theorem enlarge_many {d D : ℕ} (hd : d ≤ D) (n : ℕ) (c : List ℕ) (k : ℤ)
    (hk : 2*k ≤ ((n*d + c.sum : ℕ):ℤ)) :
    (d+1)^n * W (List.replicate n D ++ c) k ≤
    (D+1)^n * W (List.replicate n d ++ c) k := by
  induction n generalizing c with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul] at hk
    have hp : 2*k ≤ (d:ℤ) + (List.replicate n D ++ c).sum := by
      rw [List.sum_append,List.sum_replicate,nsmul_eq_mul,Nat.cast_id]
      have := Nat.mul_le_mul_left n hd
      omega
    have h1 := enlarge hd (List.replicate n D ++ c) k hp
    have h2 := ih (d::c) (by rw [List.sum_cons]; omega)
    rw [move,move] at h2
    rw [List.replicate_succ,List.replicate_succ,List.cons_append,List.cons_append]
    calc
      _ = (d+1)^n * ((d+1) * W (D :: (List.replicate n D ++ c)) k) := by
        rw [pow_succ,Nat.mul_assoc]
      _ ≤ _ := Nat.mul_le_mul_left _ h1
      _ = (D+1) * ((d+1)^n * W (d :: (List.replicate n D ++ c)) k) := by rw [Nat.mul_left_comm]
      _ ≤ _ := Nat.mul_le_mul_left _ h2
      _ = _ := by rw [pow_succ',Nat.mul_assoc]

theorem enlarge_uniform {d D : ℕ} (hd : d ≤ D) (n : ℕ) (k : ℤ)
    (hk : 2*k ≤ ((n*d:ℕ):ℤ)) :
    (d+1)^n * W (List.replicate n D) k ≤ (D+1)^n * W (List.replicate n d) k := by
  simpa using enlarge_many hd n [] k (by simpa using hk)

end FixedRank.OrderedCount
