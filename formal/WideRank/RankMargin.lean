import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! At a cubic mass scale, choose geometric radii whose exponential
cost including the extra rows is below the gain from one independent bit at each of L² cells. -/
namespace FixedRank.WideRank

private theorem absorb {L r : ℕ} (hr : r+1 ≤ L^4) :
    (r:ℝ)+1 ≤ Real.exp (4*(L:ℝ)) := by
  have h : (L:ℝ) ≤ Real.exp L :=
    (le_add_of_nonneg_right zero_le_one).trans (Real.add_one_le_exp _)
  calc
    _ ≤ (L:ℝ)^4 := by exact_mod_cast hr
    _ ≤ Real.exp (L:ℝ)^4 := pow_le_pow_left₀ (Nat.cast_nonneg _) h _
    _ = _ := by rw [← Real.exp_nat_mul]; norm_num

private theorem exp_half_le_two : Real.exp (1/2) ≤ 2 := by
  rw [← Real.le_log_iff_exp_le (by norm_num : (0:ℝ) < 2)]
  refine le_trans ?_ (Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 2))
  norm_num

private theorem cost {L D E s t : ℝ} (hL : 1000000000000 ≤ L)
    (hs : s ≤ 20000*L^3) (ht : 1000000000000000*t ≤ s)
    (hd : 0 < D) (he : 0 < E) (hdlo : L ≤ 1000000000*D)
    (hdhi : 1000000000*(D+1) ≤ 2*L) (heq : E = 1000000*L) :
    4*L+4*L+(t/D+s/E+4*D+(D+1)*(4*E))+L^2/10 < L^2*(1/2) := by
  have hl : 0 < L := by linarith only [hL]
  have htd : t/D ≤ L^2/50 := by
    rw [div_le_iff₀ hd]
    linarith only [ht,hs,mul_le_mul_of_nonneg_right hdlo (sq_nonneg L)]
  have hse : s/E ≤ L^2/50 := by
    rw [div_le_iff₀ he,heq]
    linarith only [hs]
  have hde : (D+1)*(4*E) ≤ L^2/100 := by
    rw [heq]
    linarith only [mul_le_mul_of_nonneg_right hdhi hl.le,sq_nonneg L]
  have hdl : D ≤ L := by linarith only [hdhi,hl]
  linarith only [htd,hse,hde,hdl,hl,mul_le_mul_of_nonneg_right hL hl.le]

theorem margin {L a s t : ℕ} (hL : 10^12 ≤ L) (hs : s ≤ 20000*L^3)
    (ha : a ≤ 3*s) (ht : 10^15*t ≤ s) :
    ∃ D E : ℕ, 0 < D ∧ 0 < E ∧
      ((t:ℝ)+1)*((a:ℝ)+1)*Real.exp ((t:ℝ)/D+(s:ℝ)/E+4*D+((D:ℝ)+1)*(4*E)) *
        Real.exp ((L:ℝ)^2/10) <
        (2:ℝ)^(L^2) := by
  norm_num at hL ht
  let D := L/1000000000+1
  let E := 1000000*L
  have hl : 0 < L := by omega
  have hd : 0 < D := by omega
  have he : 0 < E := by unfold E; positivity
  have hdlo : L ≤ 1000000000*D := by omega
  have hdhi : 1000000000*(D+1) ≤ 2*L := by omega
  have h4 : 60001*L^3 ≤ L^4 := by
    rw [pow_succ L 3,Nat.mul_comm 60001]
    exact Nat.mul_le_mul_left _ (by omega)
  have h3 : 0 < L^3 := by positivity
  have ht' := absorb (show t+1 ≤ L^4 by omega)
  have ha' := absorb (show a+1 ≤ L^4 by omega)
  refine ⟨D,E,hd,he,?_⟩
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_right (mul_le_mul ht' ha' (by positivity) (Real.exp_pos _).le) (Real.exp_pos _).le) (Real.exp_pos _).le) ?_
  refine lt_of_lt_of_le ?_ (pow_le_pow_left₀ (Real.exp_pos _).le exp_half_le_two (L^2))
  rw [← Real.exp_add,← Real.exp_add,← Real.exp_add,← Real.exp_nat_mul,Real.exp_lt_exp,Nat.cast_pow]
  exact cost (by exact_mod_cast hL) (by exact_mod_cast hs) (by exact_mod_cast ht)
    (Nat.cast_pos.mpr hd) (Nat.cast_pos.mpr he) (by exact_mod_cast hdlo)
    (by exact_mod_cast hdhi) (by exact_mod_cast (rfl : E = 1000000*L))

end FixedRank.WideRank
