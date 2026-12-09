import Decay.Scale
import Decay.Multiple
import Decay.Pair
import Decay.Chord

/-! The transform of a single uniform degree-g monomial has a
quadratic deficit at the origin and a fixed deficit away from it.
The constant is independent of the degree. -/
namespace FixedRank.Decay
open Finset Cycles Conditioned
open Concentration (Letters)
noncomputable section
variable {d g : ℕ}

def rate (d : ℕ) : ℝ :=
  min (1/2) ((4 / Real.pi ^ 2) / (8 * ((factor d : ℝ) ^ (d+1))))

def loss (d g : ℕ) (t : ℝ) : ℝ :=
  rate d * min 1 ((width d g:ℝ) * |t|) ^ 2

theorem rate_pos (d : ℕ) : 0 < rate d := by
  unfold rate factor
  positivity

theorem loss_le (d g : ℕ) (t : ℝ) : loss d g t ≤ 1/2 := by
  have h : 0 ≤ min 1 ((width d g:ℝ)*|t|) := by positivity
  have h1 : min 1 ((width d g:ℝ)*|t|) ^ 2 ≤ 1 := pow_le_one₀ h (min_le_left _ _)
  exact (mul_le_of_le_one_right (rate_pos d).le h1).trans (min_le_left _ _)

theorem letter_deficit (hg : d+2 ≤ g) (θ : Fin (d+1) → ℝ) (j : Fin (d+1))
    (ht : |θ j| ≤ Real.pi) :
    ‖single (letterWave g (Fin.cons 0 θ))‖ ≤ 1 - loss d g (θ j) := by
  let : Nonempty (Letters d g) := ⟨⟨fun _ => 0, by simp⟩⟩
  let w := letterWave g (Fin.cons 0 θ)
  let R := (factor d : ℝ) ^ (d+1)
  let B := (width d g : ℝ) ^ (d+1)
  let t := min 1 ((width d g : ℝ)*|θ j|)
  have ht0 : 0 ≤ t := by unfold t; positivity
  have hB : 0 < B := pow_pos (Nat.cast_pos.mpr (width_pos hg)) _
  have hR : 0 < R := by unfold R factor; positivity
  obtain ⟨h,hh,htl,htu⟩ := exists_multiple (L := width d g) (θ j) ht
  have hb : (d+1) * width d g + h ≤ g :=
    (Nat.add_le_add_left hh _).trans (width_budget d g)
  have hw : ∀ v, ‖w v‖ = 1 := norm_letterWave g _
  have hp := pair_deficit w hw (box j h hb) (box j 0 (by omega))
    (wave ((h:ℝ)*θ j)) (box_wave j h hb θ)
  rw [box_card, Nat.cast_pow] at hp
  have hm : (Fintype.card (Letters d g) : ℝ) ≤ R * B := by
    unfold R B
    exact_mod_cast letters_upper hg
  have h0 : 0 ≤ 1 - ‖single w‖ := sub_nonneg.mpr (norm_single_le w (fun v => (hw v).le))
  have hl : (4 / Real.pi ^ 2) * t ^ 2 ≤ 8 * R * (1 - ‖single w‖) := by
    apply (mul_le_mul_iff_right₀ hB).mp
    calc
      _ ≤ B * ‖wave ((h:ℝ)*θ j) - 1‖ ^ 2 :=
        mul_le_mul_of_nonneg_left ((mul_le_mul_of_nonneg_left
          (pow_le_pow_left₀ ht0 htl 2) (by positivity)).trans (wave_lower _ htu)) hB.le
      _ ≤ 8 * (Fintype.card (Letters d g):ℝ) * (1 - ‖single w‖) := hp
      _ ≤ 8 * (R * B) * (1 - ‖single w‖) :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hm (by norm_num)) h0
      _ = _ := by ring
  apply le_sub_comm.mpr
  change rate d * t ^ 2 ≤ 1 - ‖single w‖
  refine (mul_le_mul_of_nonneg_right (min_le_right _ _) (sq_nonneg t)).trans ?_
  rw [div_mul_eq_mul_div]
  exact (div_le_iff₀ (show 0 < 8*R by positivity)).mpr (hl.trans_eq (mul_comm _ _))

end
end FixedRank.Decay
