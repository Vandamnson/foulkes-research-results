import EdgeTransfer.Polynomial
import EdgeTransfer.Tail
import Variation.Multiplier
import EdgeTransfer.Envelope

/-! Separate angular scales for the count, the first contrast, and the last row. -/
namespace FixedRank.EdgeTransfer
open Finset Extraction
noncomputable section

def scales (a : ℝ) : Fin 3 → ℝ := ![Real.sqrt a,a*Real.sqrt a,Real.sqrt a]

def kernel (a c s u : ℝ) (m : ℕ) : ℝ :=
  (1+(s*u)^2)^m * Real.exp (-(c * min ((s*u)^2) a))

theorem integrate {c : ℝ} (hc : 0 < c) (m : ℕ) :
    ∃ K : ℝ, 0 < K ∧ ∀ a : ℝ, 1 ≤ a → ∀ Q Z : ℝ, 0 ≤ Q → 0 < Z →
      ∀ F : (Fin 3 → ℝ) → ℂ, (∀ θ, (∀ i, |θ i| ≤ Real.pi) →
        ‖F θ‖ * Z ≤ Q * ∏ i, kernel a c (scales a i) (θ i) m) →
      ‖average 3 F‖ * Z ≤ Q*K / (a^2 * Real.sqrt a) := by
  obtain ⟨C,hC,h⟩ := coordinate hc 0 (m+1)
  refine ⟨C^3,by positivity,?_⟩
  intro a ha Q Z hQ hZ F hF
  have ha' := zero_lt_one.trans_le ha
  have hs (i : Fin 3) : 0 < scales a i ∧ scales a i ≤ a*Real.sqrt a := by
    have hs' := le_mul_of_one_le_left (Real.sqrt_nonneg a) ha
    fin_cases i
    · exact ⟨Real.sqrt_pos.mpr ha',hs'⟩
    · exact ⟨mul_pos ha' (Real.sqrt_pos.mpr ha'),le_rfl⟩
    · exact ⟨Real.sqrt_pos.mpr ha',hs'⟩
  have hh : ‖average 3 F‖ ≤ (Q*C^3/Z) * ∏ i, (1/scales a i) := by
    refine ellipsoid _ (fun i => (hs i).1) (by positivity) F ?_
    intro θ hθ
    have hb (i : Fin 3) :
        kernel a c (scales a i) (θ i) m * (1+(scales a i*θ i)^2) ≤ C := by
      have hu := h a ha |scales a i*θ i| (abs_nonneg _) (by
        rw [abs_mul,abs_of_pos (hs i).1,mul_comm,mul_assoc]
        exact mul_le_mul (hθ i) (hs i).2 (hs i).1.le Real.pi_pos.le)
      rw [pow_zero,one_mul,sq_abs,pow_succ _ m,← mul_assoc,mul_comm (Real.exp _)] at hu
      exact hu
    apply (le_div_iff₀ hZ).mpr
    rw [mul_right_comm]
    refine (mul_le_mul_of_nonneg_right (hF θ hθ) (prod_nonneg fun _ _ => by positivity)).trans ?_
    rw [mul_assoc,← prod_mul_distrib]
    refine mul_le_mul_of_nonneg_left ?_ hQ
    have hp := prod_le_prod₀ (s:=univ) (fun i _ => show 0 ≤
      kernel a c (scales a i) (θ i) m * (1+(scales a i*θ i)^2) by unfold kernel; positivity)
      (fun i _ => hb i)
    simpa only [prod_const,card_univ,Fintype.card_fin] using hp
  refine (mul_le_mul_of_nonneg_right hh hZ.le).trans_eq ?_
  rw [Fin.prod_univ_three]
  change Q*C^3/Z*(1/Real.sqrt a*(1/(a*Real.sqrt a))*(1/Real.sqrt a))*Z = _
  have hsa := Real.sqrt_pos.mpr ha'
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha'.le]

end
end FixedRank.EdgeTransfer


/-! The extra-shell perturbation contributes one inverse square root
of the degree relative to the scale of the signed integral. -/
namespace FixedRank.EdgeTransfer
open EdgeWall Shells Extraction Variation CompactEdge
noncomputable section

theorem scaled {a c K L : ℝ} (ha : 0 < a) (hc : 0 < c) (hK : 0 ≤ K) (hL : 0 ≤ L)
    (u y w : ℝ) :
    Real.exp (-c*a*(u^2+w^2+min ((a*y)^2) 1))*(L*y^2/2)*4*
      (K*(|u|+2*a*|y|+|w|)) * (a^3*Real.sqrt a) ≤
    8*K*L*(kernel a c (Real.sqrt a) u 2 * kernel a c (a*Real.sqrt a) y 2 *
      kernel a c (Real.sqrt a) w 2) := by
  let x := Real.sqrt a*u
  let r := a*Real.sqrt a*y
  let v := Real.sqrt a*w
  have he := exp_bound ha hc u y w
  have hp := poly_bound x r v
  have hb := mul_le_mul he hp (by positivity) (by positivity)
  have hr : r^2 = a^3*y^2 := by
    unfold r
    rw [mul_pow,mul_pow,Real.sq_sqrt ha.le]
    ring
  have hs : |x|+2*|r|+|v| = (|u|+2*a*|y|+|w|)*Real.sqrt a := by
    unfold x r v
    simp only [abs_mul, abs_of_pos ha,abs_of_nonneg (Real.sqrt_nonneg a)]
    ring
  rw [hr,hs] at hb
  refine le_trans ?_ ((mul_le_mul_of_nonneg_left hb (by positivity : 0 ≤ 2*K*L)).trans ?_)
  · exact le_of_eq (by ring)
  · rw [← hr]
    unfold kernel x r v
    exact le_of_eq (by ring)

theorem weighted {ε : ℝ} (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ {a b : ℕ}, 2 ≤ a → b ≤ 2*a → ∀ l : Shape 2, Antitone l →
    ∀ (z : ℝ) (x : Fin 3 → ℝ), 0 < z → z < 1 → x 0 = 1 → x 1 = 1 →
    (∀ i, 0 < x i ∧ x i ≤ 1) → ε ≤ x 1^(a+1) → ε ≤ z*x 2 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    ∀ K : ℝ, 0 ≤ K → ∀ H : (Fin 3 → ℝ) → ℂ, (∀ ψ, ‖H ψ‖ ≤ K*size b ψ) →
    ‖average 3 (fun ψ => corrected a b l z x swaps ψ * H ψ)‖ ≤
      K * (C*width l/(a:ℝ)^6) := by
  have hc : 0 < ε^2/600000 := by positivity
  obtain ⟨C,hC,h⟩ := integrate hc 2
  refine ⟨8*C,by positivity,?_⟩
  intro a b ha hab l hl z x hz hz1 hx0 hx1 hx hq hzt hb hi hj K hK H hH
  have ha' : (1:ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
  have ha0 := zero_lt_one.trans_le ha'
  have hL := zero_le_one.trans (width_ge l hl)
  have ht := h a ha' (8*K*width l) ((a:ℝ)^3*Real.sqrt a) (by positivity) (by positivity)
    (fun ψ => corrected a b l z x swaps ψ * H ψ)
  have hbound (ψ : Fin 3 → ℝ) (hψ : ∀ i, |ψ i| ≤ Real.pi) :
      ‖corrected a b l z x swaps ψ * H ψ‖ * ((a:ℝ)^3*Real.sqrt a) ≤
        8*K*width l * ∏ i, kernel a (ε^2/600000) (scales a i) (ψ i) 2 := by
    have hf := global ha l hl hz hz1 hx0 hx1 hx hε hq hzt hb hi hj ψ hψ
    have hh : ‖H ψ‖ ≤ K * (|ψ 0|+2*(a:ℝ)*|ψ 1|+|ψ 2|) := by
      have hba : (b:ℝ) ≤ 2*(a:ℝ) := by exact_mod_cast hab
      exact (hH ψ).trans (mul_le_mul_of_nonneg_left (add_le_add
        (add_le_add le_rfl (mul_le_mul_of_nonneg_right hba (abs_nonneg _))) le_rfl) hK)
    rw [norm_mul,Fin.prod_univ_three]
    exact (mul_le_mul_of_nonneg_right (mul_le_mul hf hh (norm_nonneg _) (by positivity))
      (by positivity)).trans (scaled ha0 hc hK hL (ψ 0) (ψ 1) (ψ 2))
  have he := ht hbound
  have hs := Real.sqrt_pos.mpr ha0
  apply (mul_le_mul_iff_left₀ (by positivity : 0 < (a:ℝ)^3*Real.sqrt a)).mp
  refine he.trans_eq ?_
  field_simp
  ring_nf
  rw [Real.sq_sqrt ha0.le]

end
end FixedRank.EdgeTransfer
