import LowerSeed.Correction
import FirstStrip.Small

/-! After correcting the extra rows, equalize the number of slots
and each of the two leading tail entries. This preserves the excess
of the second row over the slot count. -/
namespace FixedRank.LowerSeed
open RankLayer
variable {d b : ℕ}

theorem small (d : ℕ) (hb : 4 ≤ b) :
    0 < block 3 b (rows 2 2 (0 : Fin d → ℕ)) := by
  rw [pad_block (a:=2) d le_rfl (by omega)]
  exact FirstStrip.three_two.trans_le (FreeLayer.block_raise _ _ _ (by omega))

theorem reserve (d : ℕ) : ∃ C : ℕ, ∀ (v : Fin d → ℕ), Antitone v →
    ∀ b : ℕ, 4 ≤ b → C*(mass v+1) ≤ b →
    ∃ h : ℕ, h ≤ C*(mass v+1) ∧ 0 < block h b (rows h h v) := by
  obtain ⟨C,hC⟩ := correction d
  refine ⟨3*C,?_⟩
  intro v hv b hb hcb
  obtain ⟨k,D,u,hk,hku,hD,hu,hgap,hl,hp⟩ := hC v hv
  obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : k ≠ 0)
  rw [← block_full hl 1 (by simp) hgap] at hp
  have ht : tail (correctionShape v (k+1) D u) = rows u u v := by
    funext i
    simp [tail,correctionShape,rows]
  rw [ht] at hp
  rw [Nat.mul_assoc] at hcb
  have h := (Int.ofNat_lt.mp hp).trans_le (block_raise _ _ (show D ≤ b by omega))
  let j := u-(k+1)
  have hs := h.trans_le (block_add_many _ j _ (small d hb))
  rw [rows_smul,smul_zero,rows_add,add_zero] at hs
  have he : k+1+j*3 = u+j*2 := by unfold j; omega
  rw [he] at hs
  refine ⟨u+j*2,?_,hs⟩
  rw [Nat.mul_assoc]
  unfold j
  omega

end FixedRank.LowerSeed
