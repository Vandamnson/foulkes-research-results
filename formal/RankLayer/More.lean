import RankLayer.Slots
import FixedRank.DropLast
import FreeLayer.Blocks

/-! Adjoining zero rows to a three-row outer increment. -/
namespace FixedRank.RankLayer
open Finset
variable {d a b r s : ℕ}

def rows (r s : ℕ) (v : Fin d → ℕ) : Slot (d+2) := Fin.cons r (Fin.cons s v)

theorem rows_mass (r s : ℕ) (v : Fin d → ℕ) : mass (rows r s v) = r + (s + mass v) := by
  rw [rows,mass_tail,mass_tail (tail _)]
  simp [tail,mass]

theorem rows_add (r s r' s' : ℕ) (v w : Fin d → ℕ) :
    rows r s v + rows r' s' w = rows (r+r') (s+s') (v+w) := by
  funext i
  cases i using Fin.cases with
  | zero => simp [rows]
  | succ i => cases i using Fin.cases <;> simp [rows]

theorem rows_smul (r s k : ℕ) (v : Fin d → ℕ) :
    k • rows r s v = rows (k*r) (k*s) (k • v) := by
  funext i
  cases i using Fin.cases with
  | zero => simp [rows]
  | succ i => cases i using Fin.cases <;> simp [rows]

theorem cons_anti {v : Fin d → ℕ} (hv : Antitone v) (hr : ∀ i, v i ≤ r) :
    Antitone (Fin.cons r v : Fin (d+1) → ℕ) := by
  intro i j hij
  cases i using Fin.cases with
  | zero =>
    cases j using Fin.cases with
    | zero => exact le_rfl
    | succ j => simpa using hr j
  | succ i =>
    cases j using Fin.cases with
    | zero => simp at hij
    | succ j => simpa using hv (Fin.succ_le_succ_iff.mp hij)

theorem rows_anti {v : Fin d → ℕ} (hv : Antitone v) (hr : s ≤ r) (hs : ∀ i, v i ≤ s) :
    Antitone (rows r s v) := by
  have h := cons_anti hv hs
  apply cons_anti h
  intro i
  exact (h (Fin.zero_le i)).trans (by simpa using hr)

theorem rows_shape (d : ℕ) (hr : s ≤ r) (ht : r+s+r ≤ a*b) :
    IsShape a b (completeSlot (a*b) (rows r s (0 : Fin d → ℕ))) := by
  let l := completeSlot (a*b) (rows r s (0 : Fin d → ℕ))
  have h₁ : Antitone (tail l) := by
    rw [show tail l = rows r s (0 : Fin d → ℕ) from tail_completeSlot _ _]
    exact rows_anti (fun _ _ _ => le_rfl) hr (fun _ => Nat.zero_le _)
  have h₂ : mass (tail l) + tail l 0 ≤ a*b := by
    unfold l
    rw [tail_completeSlot,rows_mass]
    simpa [rows,mass] using ht
  simpa only [l,tail_completeSlot] using CapSlice.lift_shape h₁ h₂

theorem pad_coeff (d : ℕ) (hr : s ≤ r) (ht : r+s+r ≤ a*b) :
    coeff a b (completeSlot (a*b) (rows r s (0 : Fin d → ℕ))) =
      coeff a b (completeSlot (a*b) (rows r s (0 : Fin 0 → ℕ))) := by
  induction d with
  | zero => rfl
  | succ d ih =>
    have hz : completeSlot (a*b) (rows r s (0 : Fin (d+1) → ℕ)) (Fin.last (d+3)) = 0 := by
      simp [completeSlot,rows]
    rw [drop_last_coeff (rows_shape (d+1) hr ht) hz]
    refine Eq.trans ?_ ih
    apply congrArg (coeff a b (d:=d+2))
    funext i
    cases i using Fin.cases with
    | zero =>
      change a*b - mass (rows r s (0 : Fin (d+1) → ℕ)) = a*b - mass (rows r s (0 : Fin d → ℕ))
      rw [rows_mass,rows_mass]
      simp [mass]
    | succ i =>
      cases i using Fin.cases with
      | zero => simp [completeSlot,rows]
      | succ i => cases i using Fin.cases <;> rfl

theorem pad_block (d : ℕ) (hr : s ≤ r) (ht : r+s+r ≤ a*b) :
    block (a+1) b (rows r s (0 : Fin d → ℕ)) = FreeLayer.block (a+1) b r s := by
  have ht' := ht.trans (Nat.mul_le_mul_right b (Nat.le_succ a))
  have he (d : ℕ) :
      (block (a+1) b (rows r s (0 : Fin d → ℕ)) : ℤ) =
        coeff (a+1) b (completeSlot ((a+1)*b) (rows r s (0 : Fin 0 → ℕ))) -
        coeff a b (completeSlot (a*b) (rows r s (0 : Fin 0 → ℕ))) := by
    have h := block_gap (rows_shape d hr ht)
    rw [tail_completeSlot,pad_coeff d hr ht,
      coeff_eq_of_tail (a+1) b ((tail_completeSlot (a*b) (rows r s (0 : Fin d → ℕ))).trans
        (tail_completeSlot ((a+1)*b) _).symm),pad_coeff d hr ht'] at h
    exact h
  apply Nat.cast_injective (R:=ℤ)
  rw [he d,← he 0]
  have hw : wt (a+1) b (rows r s (0 : Fin 0 → ℕ)) = FreeLayer.wt (a+1) b r s := by
    funext i
    fin_cases i
    · simp [wt,FreeLayer.wt,mass,rows,Fin.sum_univ_two]
      ring
    · rfl
    · rfl
  unfold block FreeLayer.block
  rw [hw]
  rfl

end FixedRank.RankLayer
