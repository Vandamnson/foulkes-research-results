import DegreePad.Balance
import AnchorClasses.Detect

namespace FixedRank.DegreePad
open Finset AnchorClasses
variable {n : ℕ}

def hit (i r : Slot n) : ℕ := if i = r then 1 else 0

theorem hit_sum (i : Slot n) : ∑ r, hit i r = 1 := by simp [hit]

def mask (i j r : Slot n) : ℕ := if color i = color j then 0 else hit i r + hit j r

def maskDeg (r : Slot n) := ∑ i, ∑ j, mask i j r

def maskSize (n : ℕ) := ∑ i : Slot n, ∑ j : Slot n, if color i = color j then (0:ℕ) else 1

theorem sum_mask (n : ℕ) : ∑ r : Slot n, maskDeg r = 2*maskSize n := by
  unfold maskDeg maskSize
  rw [sum_comm,mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm,mul_sum]
  refine sum_congr rfl fun j _ => ?_
  by_cases h : color i = color j
  · simp [mask,h]
  · simp only [mask,ite_eq_right h,sum_add_distrib,hit_sum]; decide

theorem mask_le (r : Slot n) : maskDeg r ≤ 2*(n+12) := by
  have h : maskDeg r ≤ ∑ i : Slot n, ∑ j : Slot n, (hit i r + hit j r) := by
    refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
    unfold mask
    split <;> simp
  calc
    _ ≤ _ := h
    _ = _ := by
      simp [hit,sum_add_distrib,Slot,Fintype.card_sum]
      omega

def window (i : Fin n) (r : Slot n) : ℕ := ∑ j : Fin 4, hit (rep n (i.val+j.val)) r

def probeDeg (r : Slot n) := ∑ i : Fin n, (n-1-i.val) * window i r

def probeSize (n : ℕ) := ∑ i : Fin n, 2*(n-1-i.val)

theorem sum_probe (n : ℕ) : ∑ r : Slot n, probeDeg r = 2*probeSize n := by
  unfold probeDeg probeSize
  rw [sum_comm,mul_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [← mul_sum]
  have hw : ∑ r, window i r = 4 := by
    unfold window
    rw [sum_comm]
    simp only [hit_sum]; simp
  rw [hw]
  omega

theorem column_le (r : Slot n) (j : Fin 4) :
    (∑ i : Fin n, (n-1-i.val)*hit (rep n (i.val+j.val)) r) ≤ n := by
  by_cases h : ∃ i : Fin n, rep n (i.val+j.val) = r
  · obtain ⟨i,hi⟩ := h
    rw [sum_eq_single_of_mem i (mem_univ _)]
    · simp [hit,hi]; omega
    · intro k _ hk
      have hn : rep n (k.val+j.val) ≠ r := by
        intro he
        have hc := congrArg color (he.trans hi.symm)
        rw [rep_ok (by omega),rep_ok (by omega)] at hc
        exact hk (Fin.ext (Nat.add_right_cancel hc))
      simp [hit,hn]
  · push Not at h
    simp [hit,h]

theorem probe_le (r : Slot n) : probeDeg r ≤ 4*n := by
  unfold probeDeg window
  simp only [mul_sum]
  rw [sum_comm]
  simpa using sum_le_sum (s:=univ) (fun j _ => column_le r j)

end FixedRank.DegreePad
