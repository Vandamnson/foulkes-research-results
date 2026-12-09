import ScaleWeyl.Envelope

namespace FixedRank.ScaleWeyl
open Tilt Extraction
noncomputable section

structure Control (a : ℕ) (ε K κ z : ℝ) (x : Fin 3 → ℝ) : Prop where
  hz : 0 < z
  hz2 : z ≤ 1/2
  hx0 : x 0 = 1
  hx : ∀ i, 0 < x i ∧ x i ≤ 1
  hq : ε ≤ x 1^(a+1)
  hJ : 8 ≤ br (x 2) (a+1)
  hzJ : 1/4 ≤ z*br (x 2) (a+1)
  hk : z*br (x 2) (a+1) ≤ K
  hsep : κ ≤ (x 1-x 2)*br (x 2) (a+1)

theorem ready {K κ η : ℝ} (hκ : 0 < κ) (hη : 0 < η) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a →
      8 ≤ a ∧ 108*(86352*K) ≤ η^2*Real.sqrt a ∧ 6 ≤ η*κ*Real.sqrt a := by
  obtain ⟨N,hN⟩ := EdgeError.threshold (C:=27*(86352*K)) hη
  obtain ⟨M,hM⟩ := exists_nat_gt ((6/(η*κ))^2)
  refine ⟨N+M+8,?_⟩
  intro a ha
  refine ⟨by omega,by linarith only [hN a (by omega)],?_⟩
  rw [mul_comm (η*κ),← div_le_iff₀ (mul_pos hη hκ)]
  apply le_of_sq_le_sq _ (Real.sqrt_nonneg a)
  rw [Real.sq_sqrt (Nat.cast_nonneg a)]
  exact hM.le.trans (Nat.cast_le.mpr (by omega))

theorem base_threshold {C δ : ℝ} (hC : 0 < C) (hδ : 0 < δ) :
    ∃ η : ℝ, 0 < η ∧ η ≤ 1 ∧ 23*η*C ≤ δ := by
  let η := min 1 (δ/(23*C))
  have hη : 0 < η := by unfold η; positivity
  refine ⟨η,hη,min_le_left _ _,?_⟩
  have h := (le_div_iff₀ (by positivity : 0 < 23*C)).mp
    (show η ≤ δ/(23*C) from min_le_right _ _)
  linarith only [h]

end
end FixedRank.ScaleWeyl
