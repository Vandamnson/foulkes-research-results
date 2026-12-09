import Packets.Transfer
import FixedRank.Narrow
import FixedRank.Alternant

/-! A linear gap requirement at a smaller outer degree suffices to
prove occurrence when only the second part has a fixed lower bound.
All rows except the first are unchanged when passing between degrees. -/

namespace FixedRank.Universal
open Finset Packets

variable {d a b : ℕ}

private theorem compress {n K C r T : ℕ} (hn : 0 < n)
    (ha : 2*(n*C) ≤ a) (hb : K+1 ≤ b) (hr : (K+1)*C ≤ r)
    (hfit : T ≤ b*a) (hsize : T ≤ n*r) :
    ∃ c : ℕ, K ≤ c ∧ c ≤ b ∧ T ≤ c*a ∧ c*C ≤ r := by
  have hex : ∃ c : ℕ, K+1 ≤ c ∧ T ≤ c*a := ⟨b,hb,hfit⟩
  let c := Nat.find hex
  have hc : K+1 ≤ c ∧ T ≤ c*a := Nat.find_spec hex
  have hcb : c ≤ b := Nat.find_min' hex ⟨hb,hfit⟩
  refine ⟨c, by omega, hcb, hc.2, ?_⟩
  rcases hc.1.eq_or_lt with he | hlt
  · rwa [← he]
  have hmin : ¬(K+1 ≤ c-1 ∧ T ≤ (c-1)*a) :=
    Nat.find_min hex (show c-1 < c by omega)
  have hprev : (c-1)*a < T := by omega
  apply Nat.le_of_mul_le_mul_left _ hn
  calc
    n*(c*C) = c*(n*C) := Nat.mul_left_comm _ _ _
    _ ≤ 2*(c-1)*(n*C) := Nat.mul_le_mul_right _ (by omega)
    _ = (c-1)*(2*(n*C)) := by rw [Nat.mul_assoc, Nat.mul_left_comm 2]
    _ ≤ (c-1)*a := Nat.mul_le_mul_left _ ha
    _ ≤ n*r := hprev.le.trans hsize

private theorem gap {l : Shape (d+1)} (hl : Antitone l) (T : ℕ)
    (hr : (d+2)*T ≤ l 1) :
    ∃ m : Fin (d+2), 1 ≤ m.val ∧ T ≤ columns l m := by
  by_contra hn
  have hlt : (∑ j ∈ Ici (1 : Fin (d+2)), columns l j) <
      ∑ _j ∈ Ici (1 : Fin (d+2)), T := by
    refine sum_lt_sum_of_nonempty ⟨1,mem_Ici.mpr le_rfl⟩ fun j hj => ?_
    have hj' : 1 ≤ j.val := by
      have : (1 : Fin (d+2)) ≤ j := mem_Ici.mp hj
      simpa only [Fin.val_one] using (show (1 : Fin (d+2)).val ≤ j.val from this)
    exact lt_of_not_ge fun hT => hn ⟨j,hj',hT⟩
  change ofColumns (columns l) 1 < _ at hlt
  rw [ofColumns_columns hl, sum_const, smul_eq_mul] at hlt
  have hcard : (Ici (1 : Fin (d+2))).card ≤ d+2 := by
    simpa only [Fintype.card_fin] using card_le_univ (Ici (1 : Fin (d+2)))
  exact hlt.not_ge ((Nat.mul_le_mul_right T hcard).trans hr)

private theorem rehead {l : Shape (d+1)} (hl : Antitone l) {z : ℕ}
    (hz : mass (tail l) + l 1 ≤ z) :
    Antitone (completeSlot z (tail l)) := by
  intro i j hij
  cases i using Fin.cases with
  | zero =>
    cases j using Fin.cases with
    | zero => exact le_rfl
    | succ j =>
      simp only [completeSlot, Fin.cons_succ, Fin.cons_zero]
      have h : tail l j ≤ l 1 := by
        change l j.succ ≤ l 1
        apply hl
        rw [← Fin.succ_zero_eq_one]
        exact Fin.succ_le_succ_iff.mpr (Fin.zero_le j)
      exact h.trans (by omega)
  | succ i =>
    cases j using Fin.cases with
    | zero => simp at hij
    | succ j =>
      simp only [completeSlot, Fin.cons_succ, tail]
      exact hl hij

/-- The outer degree need only reach the original bounded-support
threshold plus one. The larger rank-dependent bound is on the inner degree. -/
theorem support_at (d K B : ℕ)
    (hs : ∀ (a b : ℕ) (l : Shape (d+1)) (m : Fin (d+2)),
      1 ≤ m.val → K ≤ b → IsShape b a l → b*B ≤ columns l m → 0 < coeff b a l)
    {a b : ℕ} (ha : 2*((d+2)*((d+2)*B)) ≤ a) (hb : K+1 ≤ b)
    (l : Shape (d+1)) (hl : IsShape b a l) (hr : (K+1)*((d+2)*B) ≤ l 1) :
    0 < coeff b a l := by
  have hfit : mass (tail l) + l 1 ≤ b*a := by
    have hm : mass l = b*a := hl.2
    rw [mass_tail] at hm
    have h := hl.1 (Fin.zero_le 1)
    omega
  have htail : mass (tail l) ≤ (d+1)*l 1 := by
    calc
      _ ≤ ∑ _i : Fin (d+1), l 1 := by
        refine sum_le_sum fun i _ => ?_
        change l i.succ ≤ l 1
        apply hl.1
        rw [← Fin.succ_zero_eq_one]
        exact Fin.succ_le_succ_iff.mpr (Fin.zero_le i)
      _ = _ := by simp
  have hsize : mass (tail l) + l 1 ≤ (d+2)*l 1 := by
    rw [Nat.succ_mul (d+1)]
    exact Nat.add_le_add_right htail _
  obtain ⟨c,hK,hcb,hfit',hnum⟩ := compress (n := d+2) (K := K) (C := (d+2)*B)
    (by omega) ha hb hr hfit hsize
  let u : Shape (d+1) := completeSlot (c*a) (tail l)
  have hu : IsShape c a u :=
    ⟨rehead hl.1 hfit', mass_completeSlot (by omega : mass (tail l) ≤ c*a)⟩
  have he : tail u = tail l := tail_completeSlot _ _
  have hrow : u 1 = l 1 := by simpa only [tail, Fin.succ_zero_eq_one] using congrFun he 0
  have hg : (d+2)*(c*B) ≤ u 1 := by
    rw [hrow, Nat.mul_left_comm (d+2)]
    exact hnum
  obtain ⟨m,hm,hm'⟩ := gap hu.1 (c*B) hg
  have hp := hs a c u m hm hK hu hm'
  rw [← coeff_eq_of_tail b a he]
  exact hp.trans_le (outer_mono hu hcb)

/-- Uniform occurrence away from a bounded set of second-row lengths. -/
theorem support (d K B : ℕ)
    (hs : ∀ (a b : ℕ) (l : Shape (d+1)) (m : Fin (d+2)),
      1 ≤ m.val → K ≤ b → IsShape b a l → b*B ≤ columns l m → 0 < coeff b a l) :
    ∃ L N : ℕ, ∀ a b : ℕ, N ≤ a → N ≤ b → ∀ l : Shape (d+1),
      IsShape b a l → L ≤ l 1 → 0 < coeff b a l := by
  refine ⟨(K+1)*((d+2)*B), K+1+2*((d+2)*((d+2)*B)), ?_⟩
  intro a b ha hb l hl hr
  exact support_at d K B hs (by omega) (by omega) l hl hr

end FixedRank.Universal
