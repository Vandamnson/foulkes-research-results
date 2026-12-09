import FreeLayer.Transport
import FixedRank.Narrow
import CapSlice.Sum

/-! Operations on three-row increments in slot and degree notation. -/
namespace FixedRank.FreeLayer
open Radial Radial.Words Module
noncomputable section
variable {a b c m n r s u v : ℕ}

def wt (a b r s : ℕ) : Exponent 2 := ![(a:ℤ)*b-r-s,r,s]
def block (a b r s : ℕ) := dim a b (wt a b r s)

theorem wt_add (a b c r s u v : ℕ) :
    wt (a+c) b (r+u) (s+v) = wt a b r s + wt c b u v := by
  funext i
  fin_cases i <;> simp [wt]
  ring

theorem block_add (h : 0 < block c b u v) :
    block a b r s ≤ block (a+c) b (r+u) (s+v) := by
  unfold block
  rw [wt_add]
  exact multiply h

theorem wt_succ (a b r s : ℕ) :
    wt a (b+1) r s = CapSlice.shift a (wt a b r s) := by
  funext i
  fin_cases i <;> simp [wt,CapSlice.shift]
  ring

theorem block_raise (a r s : ℕ) (h : b ≤ n) :
    block a b r s ≤ block a n r s := by
  induction n, h using Nat.le_induction with
  | base => exact le_rfl
  | succ n _ ih =>
    apply ih.trans
    unfold block
    rw [wt_succ]
    exact raise_degree _ _ _

theorem block_add_many (a r s k : ℕ) (h : 0 < block c b u v) :
    block a b r s ≤ block (a+k*c) b (r+k*u) (s+k*v) := by
  induction k with
  | zero => simp
  | succ k ih =>
    simp only [Nat.succ_mul,← Nat.add_assoc]
    exact ih.trans (block_add h)

theorem wt_shape {l : Shape 2} (hl : IsShape a b l) :
    wt a b (l 1) (l 2) = fun i => (l i:ℤ) := by
  have h := hl.2
  rw [Fin.sum_univ_three] at h
  funext i
  fin_cases i <;> simp [wt]
  rw [← Nat.cast_mul,← h]
  push_cast
  ring

theorem block_full {l : Shape 2} (hl : IsShape (a+1) b l) (hp : l 0 < l 1 + b) :
    (block (a+1) b (l 1) (l 2) : ℤ) = coeff (a+1) b l := by
  unfold block
  rw [wt_shape hl,grid_highest_coeff _ _ _ hl,full]
  exact_mod_cast hp

theorem wt_grow (a b r s : ℕ) : wt (a+1) b r s = grow b (wt a b r s) := by
  funext i
  fin_cases i <;> simp [wt,grow,pureRow_apply]
  ring

theorem block_gap {l : Shape 2} (hl : IsShape a b l) :
    (block (a+1) b (l 1) (l 2) : ℤ) = coeff (a+1) b l - coeff a b l := by
  have ht : tail l = tail (pureRow b 2 + l) := by funext i; simp [tail,pureRow_apply]
  rw [coeff_eq_of_tail (a+1) b ht,grid_highest_coeff _ _ _ (grow_shape hl),
    grid_highest_coeff _ _ _ hl]
  have he : (fun i => ((pureRow b 2 + l) i : ℤ)) = grow b (wt a b (l 1) (l 2)) := by
    rw [wt_shape hl]
    funext i
    simp [grow]
  unfold block
  rw [he,wt_grow,split,wt_shape hl,Nat.cast_add,add_sub_cancel_right]

theorem block_tail {l : Shape 2} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ a*b) :
    (block (a+1) b (l 1) (l 2) : ℤ) = coeff (a+1) b l - coeff a b l := by
  have h := block_gap (CapSlice.lift_shape hl ht)
  rw [coeff_eq_of_tail (a+1) b (tail_completeSlot _ _),
    coeff_eq_of_tail a b (tail_completeSlot _ _)] at h
  exact h

end
end FixedRank.FreeLayer
