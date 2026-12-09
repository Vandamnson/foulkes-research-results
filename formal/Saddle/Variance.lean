import Saddle.Counterfamily
import Capture.Variance

/-! Realized geometric saddles can violate both proposed uniform estimates by
any prescribed factor, even after a degree threshold depending on the cutoff
has been chosen. All labels are those of the rank-three family in BulkCheck. -/
namespace FixedRank.Saddle
noncomputable section

theorem violations_realized (C : ℝ) (B₀ : ℕ) (A₀ : ℕ → ℕ) :
    ∃ (a B : ℕ) (u v w : ℝ), B₀ ≤ B ∧ B < a ∧ A₀ B ≤ a ∧
      BulkCheck.Saddle a B u v w ∧ C/(B:ℝ) < (a:ℝ)*v ∧
      C*(B:ℝ)^2*a < BulkCheck.variance a u v w := by
  obtain ⟨p,hp⟩ := exists_nat_gt (9*|C|+18)
  let K := p + B₀ + 18
  let B := 2*K+1
  let m := A₀ B + B + 1
  let a := K*m
  have hk : 9 ≤ K := by dsimp [K]; omega
  have hb : 18 ≤ B := by dsimp [B]; omega
  have hB₀ : B₀ ≤ B := by dsimp [B,K]; omega
  have hm : 1 ≤ m := by dsimp [m]; omega
  have hma : m ≤ a := Nat.le_mul_of_pos_left _ (by omega : 0<K)
  have hba : B < a := (show B < m by dsimp [m]; omega).trans_le hma
  obtain ⟨u,v,w,s,hv⟩ := exists_cost_lower hba hb
  have hK : 9*|C| < (K:ℝ) := by
    have hpK : (p:ℝ) ≤ K := by exact_mod_cast (show p ≤ K by dsimp [K]; omega)
    linarith only [hp,hpK]
  have hKpos : 0 < (K:ℝ) := by exact_mod_cast (show 0<K by omega)
  have hb' : (B:ℝ)=2*(K:ℝ)+1 := by exact_mod_cast (show B=2*K+1 from rfl)
  have hBpos : 0 < (B:ℝ) := by exact_mod_cast (show 0<B by omega)
  have hapos : 0 < (a:ℝ) := by exact_mod_cast (show 0<a by omega)
  refine ⟨a,B,u,v,w,hB₀,hba,(le_trans (show A₀ B ≤ m by dsimp [m]; omega) hma),s,?_,?_⟩
  · refine lt_trans ((div_lt_iff₀ hBpos).mpr ?_) hv
    linarith only [hK,hb',le_abs_self C,abs_nonneg C]
  · have hb3 : (B:ℝ) ≤ 3*(K:ℝ) := by exact_mod_cast (show B≤3*K by dsimp [B]; omega)
    have hsq := pow_le_pow_left₀ hBpos.le hb3 2
    have hleft := mul_le_mul (le_abs_self C) hsq (sq_nonneg (B:ℝ)) (abs_nonneg C)
    have hright := mul_lt_mul_of_pos_right hK (pow_pos hKpos 2)
    have hlt : C*(B:ℝ)^2 < (K:ℝ)^3 := by linarith only [hleft,hright]
    exact (mul_lt_mul_of_pos_right hlt hapos).trans_le (s.variance_lower (by omega : 1≤K) hm rfl rfl)

end
end FixedRank.Saddle
