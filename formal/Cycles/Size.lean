import Conditioned.ComplexChar

/-! Exact multiset counts and the corresponding character at unit weights.
The recurrence holds even for an empty alphabet, with a separate positivity
statement for nonempty alphabets. -/
namespace FixedRank.Cycles
open Finset Conditioned
noncomputable section

def volume (ι : Type*) [Fintype ι] [DecidableEq ι] (k : ℕ) : ℝ :=
  (Fintype.card (Sym ι k) : ℝ)

variable (ι : Type*) [Fintype ι] [DecidableEq ι]

theorem volume_zero : volume ι 0 = 1 := by
  rw [volume, Sym.card_sym_eq_multichoose, Nat.multichoose_zero_right, Nat.cast_one]

theorem volume_nonneg (k : ℕ) : 0 ≤ volume ι k := Nat.cast_nonneg _

theorem volume_pos [Nonempty ι] (k : ℕ) : 0 < volume ι k := by
  obtain ⟨i⟩ := (inferInstance : Nonempty ι)
  exact Nat.cast_pos.mpr (Fintype.card_pos_iff.mpr ⟨Sym.replicate k i⟩)

private theorem multichoose_step (n k : ℕ) :
    (k+1) * n.multichoose (k+1) = (n+k) * n.multichoose k := by
  rw [Nat.multichoose_eq, Nat.multichoose_eq, ← Nat.add_assoc n k 1, Nat.add_sub_cancel]
  cases h : n+k with
  | zero => simp
  | succ m =>
    rw [Nat.succ_sub_one, Nat.mul_comm (k+1)]
    exact (Nat.add_one_mul_choose_eq m k).symm

theorem volume_succ (k : ℕ) :
    ((k : ℝ)+1) * volume ι (k+1) = ((Fintype.card ι : ℝ) + k) * volume ι k := by
  unfold volume
  rw [Sym.card_sym_eq_multichoose, Sym.card_sym_eq_multichoose]
  exact_mod_cast multichoose_step (Fintype.card ι) k

theorem volume_lower (k : ℕ) :
    (Fintype.card ι : ℝ) * volume ι k ≤ ((k : ℝ)+1) * volume ι (k+1) := by
  rw [volume_succ]
  exact mul_le_mul_of_nonneg_right (le_add_of_nonneg_right (Nat.cast_nonneg _)) (volume_nonneg ι k)

theorem cChar_unit (k : ℕ) : cChar (fun _ : ι => (1 : ℂ)) k = (volume ι k : ℂ) := by
  simp only [cChar, cMass, Multiset.prod_map_one, sum_const, card_univ, nsmul_eq_mul,
    mul_one, volume, Complex.ofReal_natCast]

end
end FixedRank.Cycles
