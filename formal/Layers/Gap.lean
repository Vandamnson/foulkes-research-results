import Layers.ChargeSum
import Layers.Oversize

/-! The oversize terms are exactly the terms with an empty second
multiset. The difference is the sum on the complementary set. -/
namespace FixedRank.Layers
open Finset
noncomputable section
variable {d a b T : ℕ} {l : Shape (d+2)}

def inBand (a b w x k : ℕ) : Prop := x + a < w + k ∧ w + k ≤ x + b

instance bandDec (a b w x k : ℕ) : Decidable (inBand a b w x k) := by
  unfold inBand
  infer_instance

def window (a b : ℕ) (l : Shape (d+2)) (p : CorePair T d) : ℤ :=
  if inBand a b (l 1) (p.1.val.sum 0) p.2.val.card then
    weightTerm (tail (tail l)) (pairWeight p) else 0

theorem pair_diff (hab : a ≤ b) (l : Shape (d+2)) (p : CorePair T d) :
    pairTerm a l p - pairTerm b l p = window a b l p := by
  unfold pairTerm window inBand
  split_ifs <;> omega

def emptyCore (T d : ℕ) : Core T T d := ⟨0,by simp [mass]⟩

theorem sum_window_zero (a b : ℕ) (l : Shape (d+2))
    (A : Core T T (d+2)) :
    (∑ B : Core T T (d+1), if B.val.card = 0 then window a b l (A,B) else 0) =
      if inBand a b (l 1) (A.val.sum 0) 0 then
        weightTerm (tail (tail l)) (tail A.val.sum) else 0 := by
  rw [sum_eq_single_of_mem (emptyCore T (d+1)) (mem_univ _)]
  · simp [emptyCore,window,pairWeight]
  · intro B _ h
    exact ite_eq_right fun hc => h (Subtype.ext (Multiset.card_eq_zero.mp hc))

theorem band_Ioc (a b w x : ℕ) (z : ℤ) :
    (if inBand a b w x 0 then z else 0) =
      ∑ j ∈ Ioc a b, if x+j = w then z else 0 := by
  by_cases h : inBand a b w x 0
  · rw [ite_eq_left h]
    unfold inBand at h
    rw [sum_eq_single_of_mem (w-x) (mem_Ioc.mpr (by omega)), ite_eq_left (by omega)]
    intro j _ hj
    exact ite_eq_right (by omega)
  · rw [ite_eq_right h]
    unfold inBand at h
    symm
    refine sum_eq_zero fun j hj => ?_
    have := mem_Ioc.mp hj
    exact ite_eq_right (by omega)

theorem empty_window (a b : ℕ) (l : Shape (d+2)) :
    (∑ p : CorePair (mass (tail l)) d,
        if p.2.val.card = 0 then window a b l p else 0) =
      ∑ j ∈ Ioc a b, oversizeLayer j (tail l) := by
  rw [Fintype.sum_prod_type]
  simp_rw [sum_window_zero,band_Ioc]
  rw [sum_comm]
  rfl

def active (a b w x k : ℕ) : Prop := k ≠ 0 ∧ inBand a b w x k

instance activeDec (a b w x k : ℕ) : Decidable (active a b w x k) := by
  unfold active
  infer_instance

theorem interior_gap (ha : 1 ≤ a) (hab : a < b) (hl : Antitone l)
    (ht : mass (tail l) ≤ 2*a+1) (hu : mass (tail l) + l 2 ≤ 2*a+2) :
    coeff b a l - coeff a b l =
      ∑ p : CorePair (mass (tail l)) d,
        if active a b (l 1) (p.1.val.sum 0) p.2.val.card then
          weightTerm (tail (tail l)) (pairWeight p) else 0 := by
  have hl' : Antitone (tail l) := fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)
  have h2 : tail (tail l) 0 ≤ a+1 := by
    have hle := hl' (Fin.zero_le (0 : Fin (d+1)).succ)
    have hh : tail (tail l) 0 = l 2 := rfl
    change tail (tail l) 0 ≤ tail l 0 at hle
    rw [mass_tail (tail l)] at hu
    have he := slot_le_mass (tail (tail l)) 0
    omega
  rw [coeff_pair ha hl (by omega) (by omega) (by omega),
    coeff_pair (show 1 ≤ b by omega) hl ht hu (by omega)]
  have hf := fullSum_sub ha hab.le (tail l) hl' ht h2
  rw [← empty_window] at hf
  have ar (x y u v z : ℤ) (h : y - x = z) :
      (x - v) - (y - u) = (u-v)-z := by omega
  rw [ar _ _ _ _ _ hf,← sum_sub_distrib,← sum_sub_distrib]
  refine sum_congr rfl fun p _ => ?_
  rw [pair_diff hab.le]
  by_cases hz : p.2.val.card = 0 <;> simp [hz,active,window]

end
end FixedRank.Layers
