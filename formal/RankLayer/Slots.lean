import RankLayer.Lift
import CapSlice.Sum

/-! Operations on the projected dimension using only the lower rows. -/
namespace FixedRank.RankLayer
open Radial Radial.Words
noncomputable section
variable {d a b c n : ℕ} {v w : Slot d}

def wt (a b : ℕ) (v : Slot d) : Exponent d :=
  Fin.cons ((a:ℤ)*b-mass v) (fun i => (v i:ℤ))

def block (a b : ℕ) (v : Slot d) := dim a b (wt a b v)

theorem wt_add (a b c : ℕ) (v w : Slot d) :
    wt (a+c) b (v+w) = wt a b v + wt c b w := by
  funext i
  cases i using Fin.cases with
  | zero => simp [wt,mass,Finset.sum_add_distrib]; ring
  | succ i => simp [wt]

theorem block_add (h : 0 < block c b w) :
    block a b v ≤ block (a+c) b (v+w) := by
  unfold block
  rw [wt_add]
  exact multiply h

theorem block_add_many (a k : ℕ) (v : Slot d) (h : 0 < block c b w) :
    block a b v ≤ block (a+k*c) b (v+k • w) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.succ_mul,← Nat.add_assoc,succ_nsmul,← add_assoc]
    exact ih.trans (block_add h)

theorem wt_succ (a b : ℕ) (v : Slot d) :
    wt a (b+1) v = CapSlice.shift a (wt a b v) := by
  funext i
  cases i using Fin.cases with
  | zero => simp [wt,CapSlice.shift]; ring
  | succ i => simp [wt,CapSlice.shift]

theorem block_raise (a : ℕ) (v : Slot d) (h : b ≤ n) :
    block a b v ≤ block a n v := by
  induction n, h using Nat.le_induction with
  | base => exact le_rfl
  | succ n _ ih =>
    apply ih.trans
    unfold block
    rw [wt_succ]
    exact raise_degree _ _ _

theorem wt_shape {l : Shape d} (hl : IsShape a b l) :
    wt a b (tail l) = fun i => (l i:ℤ) := by
  have he : mass l = a*b := hl.2
  rw [mass_tail] at he
  funext i
  cases i using Fin.cases with
  | zero =>
    rw [wt,Fin.cons_zero,← Nat.cast_mul,← he,Nat.cast_add,add_sub_cancel_right]
  | succ i => simp [wt,tail]

theorem block_full {l : Shape d} (hl : IsShape (a+1) b l) (i : Ix d)
    (hi : i ≠ 0) (hp : l 0 < l i + b) :
    (block (a+1) b (tail l) : ℤ) = coeff (a+1) b l := by
  unfold block
  rw [wt_shape hl,grid_highest_coeff _ _ _ hl,full _ _ _ i hi]
  exact_mod_cast hp

theorem wt_grow (a b : ℕ) (v : Slot d) : wt (a+1) b v = grow b (wt a b v) := by
  funext i
  cases i using Fin.cases with
  | zero => simp [wt,grow,pureRow_apply]; ring
  | succ i => simp [wt,grow,pureRow_apply]

theorem block_gap {l : Shape d} (hl : IsShape a b l) :
    (block (a+1) b (tail l) : ℤ) = coeff (a+1) b l - coeff a b l := by
  have ht : tail l = tail (pureRow b d + l) := by funext i; simp [tail,pureRow_apply]
  rw [coeff_eq_of_tail (a+1) b ht,grid_highest_coeff _ _ _ (grow_shape hl),
    grid_highest_coeff _ _ _ hl]
  have he : (fun i => ((pureRow b d + l) i : ℤ)) = grow b (wt a b (tail l)) := by
    rw [wt_shape hl]
    funext i
    simp [grow]
  unfold block
  rw [he,wt_grow,split,wt_shape hl,Nat.cast_add,add_sub_cancel_right]

theorem block_tail {l : Shape (d+1)} (hl : Antitone (tail l))
    (ht : mass (tail l) + tail l 0 ≤ a*b) :
    (block (a+1) b (tail l) : ℤ) = coeff (a+1) b l - coeff a b l := by
  have h := block_gap (CapSlice.lift_shape hl ht)
  rw [coeff_eq_of_tail (a+1) b (tail_completeSlot _ _),
    coeff_eq_of_tail a b (tail_completeSlot _ _),tail_completeSlot] at h
  exact h

end
end FixedRank.RankLayer
