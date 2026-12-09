import ScaleWeyl.Coordinates
import EdgeOrdinary.Average

namespace FixedRank.ScaleWeyl
open ScaleBox Tilt Conditioned EdgeOrdinary
noncomputable section

theorem interpolate {Z G : ℂ} {P E η : ℝ} (hp : 1 ≤ P) (he : 0 ≤ E)
    (he1 : E ≤ 1) (hη : 0 < η) (hz : ‖Z‖ ≤ E^2) (hg : ‖G‖ ≤ E^2)
    (hd : 2*‖Z-G‖ ≤ η^2*P^3) :
    ‖Z‖ ≤ E ∧ ‖G‖ ≤ E ∧ ‖Z-G‖ ≤ η*P^2*E := by
  have h1 := pow_le_of_le_one he he1 (by decide : 2 ≠ 0)
  refine ⟨hz.trans h1,hg.trans h1,?_⟩
  have h2 := (norm_sub_le Z G).trans (add_le_add hz hg)
  have h3 : ‖Z-G‖ ≤ 2*E^2 := by linarith only [h2]
  have hp0 := zero_lt_one.trans_le hp
  have hh := mul_le_mul hd h3 (norm_nonneg _) (by positivity)
  apply le_of_sq_le_sq _ (by positivity)
  linarith only [hh,mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hp (by decide : 3 ≤ 4))
    (by positivity : 0 ≤ η^2*E^2)]

theorem centered {a : ℕ} (ha : 8 ≤ a) {z ε K η : ℝ} {x : Fin 3 → ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (hx0 : x 0 = 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (he : 0 < ε) (hq : ε ≤ x 1^(a+1))
    (hJ : 8 ≤ br (x 2) (a+1)) (hzJ : 1/4 ≤ z*br (x 2) (a+1))
    (hk : z*br (x 2) (a+1) ≤ K) (hη : 0 < η) (hs : 108*(86352*K) ≤ η^2*Real.sqrt a)
    (ψ : Fin 3 → ℝ) (hψ : ∀ i, |ψ i| ≤ Real.pi) :
    let J := br (x 2) (a+1)
    let E := damping a J (ε/14155776000000) ψ
    let Z := centeredProduct a z x ψ
    let G := gaussian a z (x 1) (x 2) ψ
    ‖Z‖ ≤ E ∧ ‖G‖ ≤ E ∧ ‖Z-G‖ ≤ η*polynomial a J ψ^2*E := by
  let J := br (x 2) (a+1)
  have hj : 0 ≤ J := by unfold J; linarith only [hJ]
  let φ : Fin 3 → ℝ := Fin.cons 0 (Fin.tail ψ)
  have hφ : φ 0 = 0 := rfl
  have h1 : φ 1 = ψ 1 := rfl
  have h2 : φ 2 = ψ 2 := rfl
  have hE : 0 ≤ energy a J (ψ 0) (ψ 1) (ψ 2) := by unfold energy; positivity
  have hE1 : damping a J (ε/14155776000000) ψ ≤ 1 :=
    Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) (Nat.cast_nonneg _)) hE)
  have hK : 0 < K := by linarith only [hk,hzJ]
  refine interpolate (coords (a:=a) hj ψ).1 (Real.exp_pos _).le hE1 hη ?_ ?_ ?_
  · have h := joint_decay ha hz (by linarith) hx hx0 he hq hJ hzJ (hψ 0) hφ
      (by rw [h1]; exact hψ 1) (by rw [h2]; exact hψ 2)
    rw [h1,h2] at h
    rw [centeredProduct,norm_mul,wave_norm,one_mul]
    refine h.trans_eq ?_
    rw [damping,← Real.exp_nat_mul]
    congr 1
    push_cast
    ring
  · rw [EdgeOrdinary.gaussian,EdgeOrdinary.realPart,Complex.norm_of_nonneg (Real.exp_pos _).le,damping,← Real.exp_nat_mul,
      Real.exp_le_exp]
    have hq' := coercive ha hz hz2 (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 he hq hJ hzJ
      (ψ 0) (ψ 1) (ψ 2)
    have hd : energy a J (ψ 0) (ψ 1) (ψ 2) ≤
        (ψ 0)^2+((a:ℝ)*ψ 1)^2+(J*ψ 2)^2 :=
      add_le_add (add_le_add le_rfl (min_le_left _ _)) (min_le_left _ _)
    push_cast
    unfold J at *
    linarith only [hq',mul_le_mul_of_nonneg_left hd (by positivity : 0 ≤ ε*a),
      mul_nonneg (by positivity : 0 ≤ ε*a) hE]
  · have h := approximation hz hz2 hx0 hx hk hφ (ψ 0)
    rw [h1,h2] at h
    exact (mul_le_mul_of_nonneg_left h (by norm_num : (0:ℝ) ≤ 2)).trans
      (gaussian_error (by omega : 1 ≤ a) hj hK hs ψ)

end
end FixedRank.ScaleWeyl
