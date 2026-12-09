import Tilt.Real
import Tilt.Brackets
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! The binary slice of the grand generating function can be compared
coefficient by coefficient after rescaling its count variable. -/
namespace FixedRank.BinaryTilt
open Tilt
noncomputable section

def ratio (q : ℝ) (a d : ℕ) := br q a / br q (a+d)

def value (q r : ℝ) (d k : ℕ) := r^k * fac q (k+d) / fac q k

theorem ratio_bounds {q : ℝ} (hq : 0 < q) {a : ℕ} (ha : 0 < a) (d : ℕ) :
    0 < ratio q a d ∧ ratio q a d ≤ 1 := by
  have hp := br_pos hq (show 0 < a+d by omega)
  exact ⟨div_pos (br_pos hq ha) hp, (div_le_one hp).mpr (br_mono hq (by omega : a ≤ a+d))⟩

theorem step {q r : ℝ} (hq : 0 < q) (d k : ℕ) :
    value q r d (k+1)*br q (k+1) = value q r d k*(r*br q (k+1+d)) := by
  have hk := (fac_pos hq k).ne'
  have hp := (br_pos hq (Nat.succ_pos k)).ne'
  unfold value
  rw [show k+1+d = k+d+1 by omega,fac_succ q (k+d),fac_succ q k,pow_succ]
  field_simp

theorem cross {q : ℝ} (hq : 0 < q) {u v : ℕ} (huv : u ≤ v) (d : ℕ) :
    br q u * br q (v+d) ≤ br q v * br q (u+d) := by
  rw [Nat.add_comm v d,Nat.add_comm u d,br_add q d v,br_add q d u]
  have hp : 0 ≤ br q d := by unfold br; exact Finset.sum_nonneg fun _ _ => by positivity
  linarith only [mul_le_mul_of_nonneg_right (br_mono hq huv) hp]

theorem peak {q : ℝ} (hq : 0 < q) {a : ℕ} (ha : 0 < a) (d k : ℕ) :
    value q (ratio q a d) d k ≤ value q (ratio q a d) d a := by
  let r := ratio q a d
  have hr : 0 < r := (ratio_bounds hq ha d).1
  have hp := br_pos hq (show 0 < a+d by omega)
  have hn (i : ℕ) : 0 ≤ value q r d i :=
    div_nonneg (mul_nonneg (pow_nonneg hr.le _) (fac_pos hq _).le) (fac_pos hq _).le
  have up (i : ℕ) (hi : i+1 ≤ a) : value q r d i ≤ value q r d (i+1) := by
    apply (mul_le_mul_iff_left₀ (br_pos hq (Nat.succ_pos i))).mp
    rw [step hq]
    apply mul_le_mul_of_nonneg_left _ (hn i)
    unfold r ratio
    rw [div_mul_eq_mul_div,le_div_iff₀ hp]
    exact cross hq hi d
  have down (i : ℕ) (hi : a ≤ i) : value q r d (i+1) ≤ value q r d i := by
    apply (mul_le_mul_iff_left₀ (br_pos hq (Nat.succ_pos i))).mp
    rw [step hq]
    apply mul_le_mul_of_nonneg_left _ (hn i)
    unfold r ratio
    rw [div_mul_eq_mul_div,div_le_iff₀ hp]
    exact cross hq (by omega : a ≤ i+1) d
  rcases le_total k a with h|h
  · have aux (j : ℕ) (hj : j ≤ a) : value q r d (a-j) ≤ value q r d a := by
      induction j with
      | zero => exact le_rfl
      | succ j ih =>
        refine (up (a-(j+1)) (by omega)).trans ?_
        rw [show a-(j+1)+1 = a-j by omega]
        exact ih (by omega)
    simpa only [Nat.sub_sub_self h] using aux (a-k) (by omega)
  · induction k, h using Nat.le_induction with
    | base => exact le_rfl
    | succ j hj ih => exact (down j hj).trans ih

theorem coefficient {q : ℝ} (hq : 0 < q) {a : ℕ} (ha : 0 < a) (d k : ℕ) :
    ratio q a d ^ k * realG q k (a+d) ≤ ratio q a d ^ a * realG q (k+d) a := by
  have hf := gaussian_fac q (realG q) (realG_zero_left q) (realG_zero_right q) (realG_step q)
  have he (i j : ℕ) : realG q i j = fac q (i+j)/(fac q i*fac q j) := by
    rw [eq_div_iff (mul_pos (fac_pos hq i) (fac_pos hq j)).ne',← mul_assoc]
    exact hf i j
  have h := peak hq ha d k
  unfold value at h
  rw [he,he,show k+d+a = k+(a+d) by omega]
  have hk := fac_pos hq k
  have hd := fac_pos hq (k+d)
  have ha' := fac_pos hq a
  have hb := fac_pos hq (a+d)
  have hsum := fac_pos hq (k+(a+d))
  field_simp at h ⊢
  nlinarith only [mul_le_mul_of_nonneg_right h hsum.le,h]

end
end FixedRank.BinaryTilt
