import LowerCost.Collapse
import DoubleEuler.Cap
import RankLayer.More

/-! Each folded row costs at most one choice of an occurrence per
unit. The cumulative exponent is the total size below row three. -/
namespace FixedRank.LowerCost
open Finset RankLayer
variable {d : ℕ}

def extra (l : Shape (d+2)) : Fin d → ℕ := fun i => l i.succ.succ.succ

theorem one_index (d : ℕ) : (0 : Fin (d+2)).succ = (1 : Fin (d+3)) := by
  apply Fin.ext
  simp

theorem two_index (d : ℕ) : (0 : Fin (d+1)).succ.succ = (2 : Fin (d+3)) := by
  apply Fin.ext
  simp [Nat.mod_eq_of_lt (show 2 < d+3 by omega)]

theorem restore (l : Shape (d+2)) : tail l = rows (l 1) (l 2) (extra l) := by
  funext i
  cases i using Fin.cases with
  | zero => simp only [tail,one_index,rows,Fin.cons_zero]
  | succ i =>
    cases i using Fin.cases with
    | zero => simp only [tail,two_index,rows,Fin.cons_succ,Fin.cons_zero]
    | succ i => simp only [tail,extra,rows,Fin.cons_succ]

theorem tail_size (l : Shape (d+2)) :
    mass (tail l) = l 1 + (l 2 + mass (extra l)) := by rw [restore,rows_mass]

theorem extra_anti {l : Shape (d+2)} (hl : Antitone l) : Antitone (extra l) := by
  intro i j hij
  exact hl (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr (Fin.succ_le_succ_iff.mpr hij)))

theorem fold_mass (l : Shape (d+3)) :
    mass (extra l) = mass (extra (foldLast l)) + l (Fin.last (d+3)) := by
  have he : extra (foldLast l) = fun i => extra l i.castSucc := by
    funext i
    simp [extra,foldLast]
  rw [he,mass,Fin.sum_univ_castSucc]
  rfl

theorem fold_one (l : Shape (d+3)) : foldLast l 1 = l 1 := by
  rw [← one_index (d+1),← one_index d]
  simp [foldLast]

theorem fold_two (l : Shape (d+3)) : foldLast l 2 = l 2 := by
  rw [← two_index (d+1),← two_index d]
  simp only [foldLast,Fin.succ_ne_zero,ite_false,add_zero]
  rfl

theorem weight_bound {D E t s : ℕ} (hd : 0 < D) (he : 0 < E)
    (a b : ℕ) (l : Shape (d+2)) (ht : l 1 ≤ t) (hs : l 2 ≤ s) :
    (weightCount a b (d:=d+2) (fun i => l i) : ℝ) ≤
      ((a:ℝ)+1)*Real.exp ((t:ℝ)/D+(s:ℝ)/E+4*D+((D:ℝ)+1)*(4*E)) *
        ((a:ℝ)+mass (extra l))^(mass (extra l)) := by
  induction d with
  | zero =>
    have hz : mass (extra l) = 0 := by simp [mass]
    rw [hz,pow_zero,mul_one]
    exact DoubleEuler.weight hd he a b l ht hs
  | succ d ih =>
    have h := ih (foldLast l) ((fold_one l).le.trans ht) ((fold_two l).le.trans hs)
    refine (Nat.cast_le (α:=ℝ) |>.mpr (collapse a b l)).trans ?_
    rw [Nat.cast_mul,Nat.cast_pow,Nat.cast_add]
    refine (mul_le_mul_of_nonneg_right h (by positivity)).trans ?_
    rw [mul_assoc,fold_mass l,pow_add]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    push_cast
    have h₁ := Nat.cast_nonneg (α:=ℝ) (l (Fin.last (d+3)))
    have h₂ := Nat.cast_nonneg (α:=ℝ) (mass (extra (foldLast l)))
    refine mul_le_mul ?_ ?_ (by positivity) (by positivity)
    · apply pow_le_pow_left₀ (by positivity)
      linarith
    · apply pow_le_pow_left₀ (by positivity)
      linarith

end FixedRank.LowerCost
