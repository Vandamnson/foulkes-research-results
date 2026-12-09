import FixedRank.OuterStep
import FixedRank.WidthCap

/-! Monotonicity in the outer degree and the resulting comparison
when the second part does not exceed the smaller degree. -/
namespace FixedRank
open Radial.Words
variable {a b d : ℕ}

theorem coeff_eq_of_tail (a b : ℕ) {l m : Shape d} (ht : tail l = tail m) :
    coeff a b l = coeff a b m := by
  unfold coeff
  refine Finset.sum_congr rfl fun σ _ => ?_
  have h : Config a b l σ = Config a b m σ := by
    unfold Config Shift
    have h' (i : Fin d) : l i.succ = m i.succ := congrFun ht i
    simp only [h']
  rw [h]

theorem outer_mono_steps (n : ℕ) {l : Shape d} (hl : IsShape a b l) :
    coeff a b l ≤ coeff (a+n) b l := by
  induction n generalizing a l with
  | zero => exact le_rfl
  | succ n ih =>
    have hh := ih (grow_shape hl)
    have ht : tail (pureRow b d + l) = tail l := by
      funext i
      simp [tail,pureRow_apply]
    rw [coeff_eq_of_tail (a+1) b ht,coeff_eq_of_tail (a+1+n) b ht,
        show a+1+n = a+n.succ by omega] at hh
    exact (outer_step hl).trans hh

theorem outer_mono {n : ℕ} {l : Shape d} (hl : IsShape a b l) (han : a ≤ n) :
    coeff a b l ≤ coeff n b l := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le han
  exact outer_mono_steps k hl

theorem narrow_compare {l : Shape (d+1)} (hl : Antitone (tail l))
    (hr : tail l 0 ≤ a) (ht : mass (tail l) + tail l 0 ≤ a*a)
    (hab : a ≤ b) : Compare a b l := by
  let m : Shape (d+1) := Fin.cons (a*a - mass (tail l)) (tail l)
  have hm : IsShape a a m := by
    constructor
    · intro i j hij
      cases i using Fin.cases with
      | zero =>
        cases j using Fin.cases with
        | zero => exact le_rfl
        | succ j =>
          simp only [m,Fin.cons_succ,Fin.cons_zero]
          have h := hl (Fin.zero_le j)
          omega
      | succ i =>
        cases j using Fin.cases with
        | zero => simp at hij
        | succ j =>
          simp only [m,Fin.cons_succ]
          exact hl (Fin.succ_le_succ_iff.mp hij)
    · rw [Fin.sum_univ_succ]
      simp only [m,Fin.cons_zero,Fin.cons_succ]
      exact Nat.sub_add_cancel (by omega : mass (tail l) ≤ a*a)
  have he : tail m = tail l := by funext i; simp [tail,m]
  have h := outer_mono hm hab
  rw [coeff_eq_of_tail a a he,coeff_eq_of_tail b a he] at h
  unfold Compare
  rw [coeff_cap a l hl hr hab]
  exact h

theorem narrow_rank {l : Shape (d+1)} (hl : Antitone (tail l))
    (hr : tail l 0 ≤ a) (ha : d+2 ≤ a) (hab : a ≤ b) : Compare a b l := by
  apply narrow_compare hl hr _ hab
  have hs : mass (tail l) ≤ (d+1) * a := by
    calc
      _ ≤ ∑ _i : Fin (d+1), a := Finset.sum_le_sum fun i _ => (hl (Fin.zero_le i)).trans hr
      _ = _ := by simp
  have hm := Nat.mul_le_mul_right a ha
  rw [Nat.succ_mul (d+1) a] at hm
  omega

theorem Sample.bad_width (x : Sample d) (h : x.Bad) (ha : d+3 ≤ x.a) :
    x.a < x.r := by
  by_contra! hr
  have ht : Antitone (tail x.l) := fun _ _ hij => h.1.2.2.1.1 (Fin.succ_le_succ_iff.mpr hij)
  have hm := narrow_rank ht (show tail x.l 0 ≤ x.a from hr) ha h.1.2.1.le
  exact h.2 ((compare_iff_increment h.1.2.1.le x.l).mp hm)

end FixedRank
