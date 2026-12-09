import Tilt.Mode
import Tilt.Brackets
import Tilt.Real

/-! Choose the tilt so that the two adjacent weights at a-1 and a agree.
The monotone recurrence then bounds the entire sum by a multiple of the
weight at a, including at radius one. -/
namespace FixedRank.Tilt
open Finset
noncomputable section

def weight (ρ ξ : ℝ) (n j : ℕ) : ℝ :=
  ξ^j * ρ^(j*(j+1)/2) * realG ρ j (n-j)

def tilt (ρ : ℝ) (a b : ℕ) : ℝ :=
  br ρ a / (ρ^a * br ρ (b+1))

theorem tilt_pos {ρ : ℝ} {a : ℕ} (hρ : 0 < ρ) (ha : 0 < a) (b : ℕ) :
    0 < tilt ρ a b :=
  div_pos (br_pos hρ ha) (mul_pos (pow_pos hρ a) (br_pos hρ (Nat.succ_pos b)))

theorem weight_pos {ρ ξ : ℝ} (hρ : 0 < ρ) (hξ : 0 < ξ) (n j : ℕ) :
    0 < weight ρ ξ n j :=
  mul_pos (mul_pos (pow_pos hξ j) (pow_pos hρ _)) (realG_pos hρ j (n-j))

theorem weight_adjacent {ρ : ℝ} (hρ : 0 < ρ) (ξ : ℝ) {n i : ℕ} (hi : i < n) :
    weight ρ ξ n (i+1) * br ρ (i+1) =
      weight ρ ξ n i * (ξ * ρ^(i+1) * br ρ (n-i)) := by
  have hg := adjacent hρ (realG ρ) (realG_zero_left ρ) (realG_zero_right ρ)
    (realG_step ρ) i (n-(i+1))
  rw [show n-(i+1)+1 = n-i by omega] at hg
  have ht : (i+1)*(i+1+1)/2 = i*(i+1)/2 + (i+1) := by
    rw [show (i+1)*(i+1+1) = i*(i+1) + 2*(i+1) by ring]
    omega
  unfold weight
  rw [mul_assoc _ (realG ρ (i+1) (n-(i+1))) _, hg, ht,
    pow_add ρ (i*(i+1)/2) (i+1), pow_succ ξ i]
  ac_rfl

theorem weight_sum {ρ : ℝ} {a : ℕ} (hρ : 0 < ρ) (hu : ρ ≤ 1) (ha : 0 < a) (b : ℕ) :
    (∑ i ∈ range (a+b+1), weight ρ (tilt ρ a b) (a+b) i) ≤
      (((a+b:ℕ):ℝ)+1)*weight ρ (tilt ρ a b) (a+b) a := by
  let ξ := tilt ρ a b
  have hξ : 0 < ξ := tilt_pos hρ ha b
  refine mode_bound_recurrence (weight ρ ξ (a+b))
    (fun i => ξ * ρ^(i+1) * br ρ (a+b-i)) (fun i => br ρ (i+1))
    (Nat.le_add_right a b) (fun i _ => (weight_pos hρ hξ _ i).le)
    (fun i _ => br_pos hρ (Nat.succ_pos i))
    (fun _ hi => weight_adjacent hρ ξ hi) ?_ ?_ ?_
  · intro i _ j hj hij
    have hj' : j < a+b := Set.mem_Iio.mp hj
    have hpow : ρ^(j+1) ≤ ρ^(i+1) :=
      pow_le_pow_of_le_one hρ.le hu (Nat.succ_le_succ hij)
    exact mul_le_mul (mul_le_mul_of_nonneg_left hpow hξ.le)
      (br_mono hρ (show a+b-j ≤ a+b-i by omega))
      (br_pos hρ (Nat.sub_pos_of_lt hj')).le (mul_pos hξ (pow_pos hρ _)).le
  · intro i _ j _ hij
    exact br_mono hρ (Nat.succ_le_succ hij)
  · rw [show a-1+1 = a by omega, show a+b-(a-1) = b+1 by omega, mul_assoc]
    exact div_mul_cancel₀ _ (mul_pos (pow_pos hρ a) (br_pos hρ (Nat.succ_pos b))).ne'

end
end FixedRank.Tilt
