import EdgeError.Interpolation

namespace FixedRank.ScaleWeyl
open Finset Extraction Weighted EdgeTransfer
noncomputable section

def scales (a J : ℝ) : Fin 3 → ℝ := ![Real.sqrt a,a*Real.sqrt a,J*Real.sqrt a]

theorem coordinate {c : ℝ} (hc : 0 < c) (m r : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ a : ℝ, 1 ≤ a → ∀ x : ℝ, 0 ≤ x → x ≤ Real.pi*(2*a*Real.sqrt a) →
      x^m * Real.exp (-(c * min (x^2) a)) * (1+x^2)^r ≤ C := by
  obtain ⟨C,hC,h⟩ := clipped_bound m r hc (by positivity : 0 < 1+2*Real.pi)
  refine ⟨C,hC,?_⟩
  intro a ha x hx hxa
  have ha0 : 0 ≤ a := zero_le_one.trans ha
  have he : x ≤ (1+2*Real.pi)*(1+min (x^2) a)^2 := by
    rcases le_total (x^2) a with hle | hle
    · rw [min_eq_left hle]
      have hp : x ≤ 1+x^2 := by nlinarith [sq_nonneg (x-1)]
      exact hp.trans ((le_self_pow₀ (le_add_of_nonneg_right (sq_nonneg _)) (by decide : 2 ≠ 0)).trans
        (le_mul_of_one_le_left (sq_nonneg _) (le_add_of_nonneg_right (by positivity))))
    · rw [min_eq_right hle]
      have hs : Real.sqrt a ≤ a := by nlinarith [Real.sq_sqrt ha0]
      refine hxa.trans ?_
      rw [show Real.pi*(2*a*Real.sqrt a) = 2*Real.pi*a*Real.sqrt a by ring,pow_two,← mul_assoc]
      exact mul_le_mul (mul_le_mul (by linarith) (by linarith) ha0 (by positivity))
        (by linarith) (Real.sqrt_nonneg _) (by positivity)
  have hm := le_min (sq_nonneg x) ha0
  have hb := h x (Real.sqrt (min (x^2) a)) hx (Real.sqrt_nonneg _)
    (by rwa [Real.sq_sqrt hm])
  rw [Real.sq_sqrt hm,mul_right_comm] at hb
  exact hb

theorem integrate {c : ℝ} (hc : 0 < c) (m : ℕ) :
    ∃ K : ℝ, 0 < K ∧ ∀ a : ℝ, 1 ≤ a → ∀ J : ℝ, 0 < J → J ≤ 2*a → ∀ Q : ℝ, 0 ≤ Q →
      ∀ F : (Fin 3 → ℝ) → ℂ, (∀ θ, (∀ i, |θ i| ≤ Real.pi) →
        ‖F θ‖ ≤ Q * ∏ i, kernel a c (scales a J i) (θ i) m) →
      ‖average 3 F‖ ≤ Q*K / (a^2 * Real.sqrt a * J) := by
  obtain ⟨C,hC,h⟩ := coordinate hc 0 (m+1)
  refine ⟨C^3,by positivity,?_⟩
  intro a ha J hJ hJa Q hQ F hF
  have ha' := zero_lt_one.trans_le ha
  have hs (i : Fin 3) : 0 < scales a J i ∧ scales a J i ≤ 2*a*Real.sqrt a := by
    have hs' := le_mul_of_one_le_left (Real.sqrt_nonneg a) (by linarith : 1 ≤ 2*a)
    fin_cases i
    · exact ⟨Real.sqrt_pos.mpr ha',hs'⟩
    · exact ⟨mul_pos ha' (Real.sqrt_pos.mpr ha'),mul_le_mul_of_nonneg_right (by linarith) (Real.sqrt_nonneg _)⟩
    · exact ⟨mul_pos hJ (Real.sqrt_pos.mpr ha'),mul_le_mul_of_nonneg_right hJa (Real.sqrt_nonneg _)⟩
  have hh : ‖average 3 F‖ ≤ (Q*C^3) * ∏ i, (1/scales a J i) := by
    refine ellipsoid _ (fun i => (hs i).1) (by positivity) F ?_
    intro θ hθ
    have hb (i : Fin 3) :
        kernel a c (scales a J i) (θ i) m * (1+(scales a J i*θ i)^2) ≤ C := by
      have hu := h a ha |scales a J i*θ i| (abs_nonneg _) (by
        rw [abs_mul,abs_of_pos (hs i).1,mul_comm]
        exact mul_le_mul (hθ i) (hs i).2 (hs i).1.le Real.pi_pos.le)
      rw [pow_zero,one_mul,sq_abs,pow_succ _ m,← mul_assoc,mul_comm (Real.exp _)] at hu
      exact hu
    refine (mul_le_mul_of_nonneg_right (hF θ hθ) (prod_nonneg fun _ _ => by positivity)).trans ?_
    rw [mul_assoc,← prod_mul_distrib]
    refine mul_le_mul_of_nonneg_left ?_ hQ
    have hp := prod_le_prod₀ (s:=univ) (fun i _ => show 0 ≤
      kernel a c (scales a J i) (θ i) m * (1+(scales a J i*θ i)^2) by unfold kernel; positivity)
      (fun i _ => hb i)
    simpa only [prod_const,card_univ,Fintype.card_fin] using hp
  refine hh.trans_eq ?_
  rw [Fin.prod_univ_three]
  change Q*C^3*(1/Real.sqrt a*(1/(a*Real.sqrt a))*(1/(J*Real.sqrt a))) = _
  have hsa := Real.sqrt_pos.mpr ha'
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha'.le]

end
end FixedRank.ScaleWeyl
