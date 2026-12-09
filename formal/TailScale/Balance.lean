import ManyEuler.Estimate
import Mathlib.Data.Nat.Find

/-! Choose the first scale at which the box has fewer cells than
the scale itself. In one step, each side loses at most a factor two. -/
namespace FixedRank.TailScale
open Finset
variable {d : ℕ}

def size (v : Slot d) (H : ℕ) : ℕ := ∏ i, (v i / H + 1)

theorem size_pos (v : Slot d) (H : ℕ) : 0 < size v H := by
  unfold size
  exact prod_pos fun _ _ => Nat.succ_pos _

theorem side_step (x : ℕ) {H : ℕ} (hH : 0 < H) :
    x / H + 1 ≤ 2 * (x / (H+1) + 1) := by
  change x / H < 2 * (x / (H+1) + 1)
  rw [Nat.div_lt_iff_lt_mul hH]
  calc
    x < (x / (H+1) + 1) * (H+1) :=
      (Nat.div_lt_iff_lt_mul (Nat.succ_pos H)).mp (Nat.lt_succ_self _)
    _ ≤ (x / (H+1) + 1) * (2*H) := Nat.mul_le_mul_left _ (by omega)
    _ = _ := by ring

theorem size_step (v : Slot d) {H : ℕ} (hH : 0 < H) :
    size v H ≤ 2^d * size v (H+1) := by
  calc
    size v H ≤ ∏ i, (2 * (v i / (H+1) + 1)) := by
      unfold size
      exact prod_le_prod₀ (fun _ _ => Nat.zero_le _) (fun i _ => side_step (v i) hH)
    _ = _ := by simp only [size,prod_mul_distrib,prod_const,card_univ,Fintype.card_fin]

theorem balance (v : Slot d) :
    ∃ H : ℕ, 0 < H ∧ H ≤ size v H ∧ size v (H+1) < H+1 ∧ size v H ≤ 2^d * H := by
  have hex : ∃ k : ℕ, size v (k+1) < k+1 := by
    refine ⟨mass v + 1,?_⟩
    have hz (i : Fin d) : v i / (mass v + 1 + 1) = 0 :=
      Nat.div_eq_of_lt (by have := slot_le_mass v i; omega)
    have he : size v (mass v + 1 + 1) = 1 := by simp [size,hz]
    rw [he]
    omega
  let H := Nat.find hex
  have hhi : size v (H+1) < H+1 := Nat.find_spec hex
  have hH : 0 < H := by have := size_pos v (H+1); omega
  have hprev : ¬ size v (H-1+1) < H-1+1 := Nat.find_min hex (show H-1 < H by omega)
  rw [Nat.sub_add_cancel hH] at hprev
  exact ⟨H,hH,le_of_not_gt hprev,hhi,
    (size_step v hH).trans (Nat.mul_le_mul_left _ (Nat.le_of_lt_succ hhi))⟩

end FixedRank.TailScale
