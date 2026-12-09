import LongScale.Source
import TiltBridge.Source
import LongScale.Lower
import ScaleWeyl.Grouped
import LargeGap.Positive
import Semigroup.Highest

/-! Uniform weight bound on the source, a balanced cut of the target, and
a lower bound on the signed integral at the cut. -/

namespace FixedRank.PowerEdge
open Conditioned Extraction
noncomputable section

def rad (r a : ℕ) : ℝ := (r:ℝ)/(r+a)

theorem radius {r a : ℕ} (hr : 0 < r) (ha : 0 < a) :
    0 < rad r a ∧ rad r a < 1 ∧
    1/(1-rad r a) = 1+(r:ℝ)/a ∧ Real.exp (-(a:ℝ)) ≤ rad r a ^ r := by
  have hr0 : 0 < (r:ℝ) := Nat.cast_pos.mpr hr
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hx : 0 < rad r a := by unfold rad; positivity
  have hx1 : rad r a < 1 := (div_lt_one (by positivity : 0 < (r:ℝ)+a)).mpr
    (lt_add_of_pos_right _ ha0)
  refine ⟨hx,hx1,?_,?_⟩
  · have hp := sub_pos.mpr hx1
    rw [div_eq_iff hp.ne']
    unfold rad
    field_simp; ring
  · have hh : (rad r a)⁻¹ ≤ Real.exp ((a:ℝ)/r) := by
      refine le_trans (le_of_eq ?_) (Real.add_one_le_exp _)
      rw [rad,inv_div]
      field_simp; ring
    have ht := pow_le_pow_left₀ (inv_nonneg.mpr hx.le) hh r
    rw [inv_pow,← Real.exp_nat_mul,mul_div_cancel₀ _ hr0.ne'] at ht
    rw [Real.exp_neg]
    exact (inv_le_comm₀ (Real.exp_pos _) (pow_pos hx _)).mpr ht

end
end FixedRank.PowerEdge

namespace FixedRank.PowerEdge
open Conditioned Extraction CompactEdge _root_.FixedRank.Tilt Finset
noncomputable section

theorem cost {z : ℝ} {x : Fin 3 → ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hx0 : x 0 = 1) (hq : 0 < x 1 ∧ x 1 < 1) (ht : 0 < x 2 ∧ x 2 < 1) (b : ℕ) :
    -Real.log (prefactor b z x) ≤ (1/(1-x 1))*(2*(z*(1/(1-x 2)))) := by
  have hq0 := hq.1
  have ht0 := ht.1
  have hz1 : z < 1 := hz2.trans_lt (by norm_num)
  have hx : ∀ i, 0 < x i ∧ x i ≤ 1 := by
    intro i
    fin_cases i
    · change 0 < x 0 ∧ x 0 ≤ 1
      rw [hx0]
      exact ⟨zero_lt_one,le_rfl⟩
    · exact ⟨hq0,hq.2.le⟩
    · exact ⟨ht0,ht.2.le⟩
  rw [LongEdge.log_eq b hz hz1 hx hx0]
  unfold tri
  calc
    _ ≤ ∑ j ∈ range (b+1), (1/(1-x 1)) * (2*(z*x 2^j)) := by
      refine sum_le_sum fun j _ => ?_
      refine le_trans ?_ (mul_le_mul_of_nonneg_right
        (LongEdge.geometric hq0.le le_rfl hq.2 (b+1-j)) (by positivity : 0 ≤ 2*(z*x 2^j)))
      rw [sum_mul]
      refine sum_le_sum fun i _ => ?_
      have hp : x 1^i*(z*x 2^j) ≤ 1/2 :=
        (mul_le_of_le_one_left (by positivity) (pow_le_one₀ hq.1.le hq.2.le)).trans
          ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.1.le ht.2.le)).trans hz2)
      exact (MovingScale.neg_log (by positivity) hp).trans_eq (by ring)
    _ = (1/(1-x 1)) * (2*(z*br (x 2) (b+1))) := by rw [br,mul_sum,mul_sum,mul_sum]
    _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left (LongEdge.geometric ht0.le le_rfl ht.2 _) hz.le) (by norm_num))
      (div_nonneg zero_le_one (sub_nonneg.mpr hq.2.le))

end
end FixedRank.PowerEdge

namespace FixedRank.PowerEdge
open Conditioned Extraction
noncomputable section

theorem scalar {a : ℕ} {X P Q M : ℝ} (hX : 0 < X) (hp : Real.exp (-(a:ℝ)) ≤ P)
    (hq : Real.exp (-(a:ℝ))*Real.exp (-(a:ℝ)) ≤ Q)
    (h : P * (1/X)^a * (Q*M) ≤ 1) :
    M ≤ (Real.exp 3 * X)^a := by
  have hP := (Real.exp_pos _).trans_le hp
  have hQ := (mul_pos (Real.exp_pos _) (Real.exp_pos _)).trans_le hq
  have hd : 0 < P * (1/X)^a * Q := by positivity
  rw [← mul_assoc] at h
  apply le_of_mul_le_mul_left _ hd
  refine h.trans ?_
  have he := mul_le_mul (mul_le_mul_of_nonneg_right hp
    (by positivity : 0 ≤ (1/X)^a)) hq (by positivity) (by positivity)
  refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right he
    (by positivity : 0 ≤ (Real.exp 3 * X)^a))
  rw [mul_pow,one_div,inv_pow,← Real.exp_nat_mul]
  symm
  calc
    _ = Real.exp (-(a:ℝ))*Real.exp (-(a:ℝ))*Real.exp (-(a:ℝ))*Real.exp ((a:ℝ)*3) *
        ((X^a)⁻¹*X^a) := by ring
    _ = _ := by
      rw [inv_mul_cancel₀ (pow_ne_zero a hX.ne'),mul_one,← Real.exp_add,
        ← Real.exp_add,← Real.exp_add,show -(a:ℝ) + -(a:ℝ) + -(a:ℝ) + (a:ℝ)*3 = 0 by ring,Real.exp_zero]

theorem source {a b : ℕ} {l : Shape 2} (hl : IsShape a b l)
    (ha : 1 ≤ a) (hr : 0 < l 1) (hs : 0 < l 2) :
    (coeff a b l : ℝ) ≤
      (Real.exp 3 * (2*(1+(l 1:ℝ)/a^2)*(1+(l 2:ℝ)/a)))^a := by
  let R := (l 1:ℝ)/(a:ℝ)^2
  let S := (l 2:ℝ)/a
  let X := 2*(1+R)*(1+S)
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hR : 0 < R := by unfold R; positivity
  have hS : 0 < S := by unfold S; positivity
  have hX : 0 < X := by unfold X; positivity
  have hz : 0 < 1/X := by positivity
  have hz2 : 1/X ≤ 1/2 := by
    apply one_div_le_one_div_of_le (by norm_num)
    unfold X
    nlinarith only [hR,hS,mul_pos hR hS]
  have hz1 := hz2.trans_lt (by norm_num : (1:ℝ)/2 < 1)
  let x : Fin 3 → ℝ := ![1,rad (l 1) a,rad (l 2) a]
  obtain ⟨hq,hq1,hqe,hqr⟩ := radius hr ha
  obtain ⟨ht,ht1,hte,hts⟩ := radius hs ha
  have hx : ∀ i, 0 < x i ∧ x i ≤ 1 := by
    intro i
    fin_cases i
    · exact ⟨zero_lt_one,le_rfl⟩
    · exact ⟨hq,hq1.le⟩
    · exact ⟨ht,ht1.le⟩
  have hcost := cost (x:=x) hz hz2 rfl ⟨hq,hq1⟩ ⟨ht,ht1⟩ b
  change -Real.log _ ≤ 1/(1-rad (l 1) a)*(2*(1/X*(1/(1-rad (l 2) a)))) at hcost
  rw [hqe,hte] at hcost
  have h1 : 1+(l 1:ℝ)/a ≤ (a:ℝ)*(1+R) := by
    rw [mul_add,mul_one,show (a:ℝ)*R = (l 1:ℝ)/a by unfold R; field_simp]
    exact add_le_add_left (Nat.one_le_cast.mpr ha) _
  have hp : Real.exp (-(a:ℝ)) ≤ prefactor b (1/X) x := by
    rw [← Real.log_le_log_iff (Real.exp_pos _) (prefactor_pos b hz hz1 hx),Real.log_exp]
    have hh := hcost.trans (mul_le_mul_of_nonneg_right h1 (by positivity))
    have hh' : (a:ℝ)*(1+R)*(2*(1/X*(1+S))) = a := by unfold X; field_simp
    change -Real.log _ ≤ (a:ℝ)*(1+R)*(2*(1/X*(1+S))) at hh
    linarith only [hh,hh']
  have hm : mon x l = rad (l 1) a ^ l 1 * rad (l 2) a ^ l 2 := by
    change (∏ i : Fin 3, x i ^ l i) = _
    rw [Fin.prod_univ_three]
    simp [x]
  have h := TiltBridge.source_le hl hz hz1 hx
  rw [joint_integral hl hz hz1 hx,hm,← Complex.ofReal_intCast,← Complex.ofReal_mul,
    ← Complex.ofReal_mul,Complex.ofReal_re] at h
  exact scalar hX hp (mul_le_mul hqr hts (Real.exp_pos _).le (pow_nonneg hq.le _)) h

end
end FixedRank.PowerEdge

namespace FixedRank.PowerEdge

theorem balanced_parts {a b m k p r s L : ℕ}
    (he : p+r+s = b*a) (hord : r ≤ p) (hb : b=m+2*k)
    (hsmall : 3*s ≤ m*a) (hlarge : m*a + L ≤ r) :
    ∃ u v : ℕ, v ≤ u ∧ s ≤ v ∧ u ≤ v+1 ∧ u+v+s=m*a ∧
      u ≤ p ∧ v ≤ r ∧ r-v ≤ p-u ∧ L ≤ r-v ∧ p-u+(r-v)=(2*k)*a := by
  rw [hb,Nat.add_mul,Nat.mul_assoc 2 k a] at he
  rw [Nat.mul_assoc 2 k a]
  refine ⟨m*a - s - (m*a - s)/2, (m*a - s)/2, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> omega

end FixedRank.PowerEdge

namespace FixedRank.PowerEdge

theorem sorted {p r s : ℕ} (hr : r ≤ p) (hs : s ≤ r) :
    Antitone (![p,r,s] : Fin 3 → ℕ) := by
  intro i j hij
  fin_cases i <;> fin_cases j <;>
    first | exact le_rfl | exact hr | exact hs | exact hs.trans hr |
      exact False.elim (by revert hij; decide)

theorem transfer :
    ∃ L N : ℕ, ∀ a b m : ℕ, N ≤ a → m+N ≤ b → ∀ k : ℕ, b=m+2*k →
    ∀ l : Shape 2, IsShape a b l → 3*l 2 ≤ m*a → m*a + L ≤ l 1 →
    ∃ μ : Shape 2, IsShape m a μ ∧ μ 2 = l 2 ∧ μ 0 ≤ μ 1+1 ∧
      coeff m a μ ≤ coeff b a l := by
  obtain ⟨L,N,hN⟩ := Universal.positive_second 1
  refine ⟨L,N,?_⟩
  intro a b m ha hm k hb l hl hsmall hlarge
  have he := hl.2.trans (Nat.mul_comm a b)
  rw [Fin.sum_univ_three] at he
  obtain ⟨u,v,hvu,hsv,hclose,huv,hup,hvr,hres,hL,hsum⟩ :=
    balanced_parts he (hl.1 (by decide : (0:Fin 3) ≤ 1)) hb hsmall hlarge
  let μ : Shape 2 := ![u,v,l 2]
  let ν : Shape 2 := ![l 0-u,l 1-v,0]
  have hu : IsShape m a μ := by
    refine ⟨sorted hvu hsv,?_⟩
    rw [Fin.sum_univ_three]
    exact huv
  have hv : IsShape (2*k) a ν := by
    refine ⟨sorted hres (Nat.zero_le _),?_⟩
    rw [Fin.sum_univ_three]
    change (l 0-u)+(l 1-v)+0 = _
    rw [Nat.add_zero,hsum]
  have hp := hN a (2*k) ha (by omega) ν hv hL
  have hl' : μ+ν = l := by
    funext i
    fin_cases i
    · exact Nat.add_sub_of_le hup
    · exact Nat.add_sub_of_le hvr
    · exact Nat.add_zero _
  refine ⟨μ,hu,rfl,hclose,?_⟩
  rw [hb,← hl']
  exact Radial.Words.add_highest hu hv hp

end FixedRank.PowerEdge

namespace FixedRank.PowerEdge
open ScaleWeyl EdgeOrdinary CompactEdge EdgeTransfer Shells EdgeWall EdgeError Extraction Conditioned _root_.FixedRank.Tilt
noncomputable section

theorem loss {B κ : ℝ} (hb : 0 < B) (hk : 0 < κ) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ r F J : ℝ, 1 ≤ r → κ^2 ≤ F*J^2 →
      0 < J → J ≤ 2*a →
      Real.exp (-(1:ℝ)*a) * ((a:ℝ)^2*Real.sqrt a*J) ≤ B/2*(r/(a:ℝ)^3*F) := by
  obtain ⟨N,hN⟩ := EdgeTarget.threshold zero_lt_one (by positivity : 0 < B*κ^2/16) 9
  refine ⟨N+1,?_⟩
  intro a ha r F J hr hf hj hja
  have ha1 : 1 ≤ (a:ℝ) := Nat.one_le_cast.mpr (by omega)
  have ha0 : 0 < (a:ℝ) := zero_lt_one.trans_le ha1
  have hs : Real.sqrt a ≤ (a:ℝ) := Real.sqrt_le_iff.mpr
    ⟨ha0.le,by rw [sq]; exact le_mul_of_one_le_right ha0.le ha1⟩
  have hpos := zero_lt_one.trans_le hr
  have h1 := mul_le_mul hr hf (sq_nonneg _) hpos.le
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (a:ℝ)^3*J^2)
  calc
    _ = Real.exp (-(1:ℝ)*a) * ((a:ℝ)^5 * Real.sqrt a * J^3) := by ring
    _ ≤ Real.exp (-(1:ℝ)*a) * ((a:ℝ)^5 * a * (2*a)^3) := by gcongr
    _ ≤ B/2 * (1*κ^2) := by linarith only [hN a (by omega)]
    _ ≤ _ := (mul_le_mul_of_nonneg_left h1 (by positivity : 0 ≤ B/2)).trans_eq (by field_simp)

theorem grouped {ε K κ : ℝ} (he : 0 < ε) (hK : 0 < K) (hκ : 0 < κ) (D : ℝ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a →
    ∀ l : Shape 2, Antitone l → ∀ (z : ℝ) (x : Fin 3 → ℝ), Control a ε K κ z x →
    x 1 = 1 → width l^2 ≤ D*(a:ℝ)^3 →
    tri a (weight z (x 1) (x 2)) = b →
    tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = ((l 0:ℝ)+l 1)/2 →
    tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 →
    Real.exp (-(1:ℝ)*a) ≤
    (average 3 (corrected a b l z x swaps)).re := by
  obtain ⟨B,hB,P,hP⟩ := box_lower hK D
  obtain ⟨η,hη,_,N,hN⟩ := ScaleWeyl.discrepancy (K:=K) he hκ (half_pos hB)
  obtain ⟨M,hM⟩ := loss hB hκ
  refine ⟨N+M+P+1,?_⟩
  intro a b ha l hl z x H hx1 hD hb hi hj
  have hJ : 0 ≤ br (x 2) (a+1) := MovingScale.br_nonneg (H.hx 2).1 _
  have ha1 : 1 ≤ a := by omega
  have hz1 : z < 1 := H.hz2.trans_lt (by norm_num)
  have hL := width_ge l hl
  have hl0 := zero_le_one.trans hL
  let R := fun ψ : Fin 3 → ℝ => pair (width l) (ψ 1)
  have h := hN a (by omega) z x H (width l/(a:ℝ)^3) (by positivity)
    (corrected a b l z x swaps) (fun _ => 0) (proxy a z (x 2) (width l)) R R
    (continuous_corrected a b l H.hz hz1 H.hx swaps) (by simp only [mul_zero]; exact continuous_const)
    (continuous_proxy _ _ _ _) (fun _ => by rw [norm_zero]; exact hη.le) (fun ψ => by
      rw [EdgeWall.grouped l z x ψ H.hx0 hx1 hb hi hj,centeredProduct,hx1,(at_one _ _ _).1]
      rfl) (fun ψ => by
      rw [hx1,(at_one (x 2) 0 0).2]
      unfold proxy leading gaussian EdgeOrdinary.realPart R pair
      rw [Complex.ofReal_mul,Complex.ofReal_mul]) (fun ψ => by
        have hp := zero_le_one.trans (coords (a:=a) hJ ψ).1
        have hr : ‖R ψ‖ ≤ width l/(a:ℝ)^3*polynomial a (br (x 2) (a+1)) ψ :=
          pair_bound ha1 hJ hl0 ψ
        refine ⟨hr.trans ?_,hr,?_⟩
        · rw [mul_assoc]
          exact le_mul_of_one_le_left (by positivity) (by norm_num)
        · rw [sub_self,norm_zero]
          positivity)
  have hav : average 3 (fun _ => (0:ℂ)) = 0 := by
    simpa only [zero_mul] using average_const_mul (0:ℂ) (fun _ : Fin 3 → ℝ => (1:ℂ))
  simp only [mul_zero,hav,sub_zero] at h
  rw [hx1,(at_one (x 2) 0 0).2] at h
  have hlow := hP a (by omega) z (x 2) (width l) H.hz H.hz2 (H.hx 2).1 (H.hx 2).2 H.hJ
    H.hzJ H.hk hL hD

  have hj0 : 0 < br (x 2) (a+1) := lt_of_lt_of_le (by norm_num : (0:ℝ) < 8) H.hJ
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hsep := H.hsep
  rw [hx1] at hsep
  have hf := pow_le_pow_left₀ hκ.le hsep 2
  rw [mul_pow] at hf
  have he' := hM a (by omega) (width l) ((1-x 2)^2) (br (x 2) (a+1)) hL hf hj0
    (ScaleBox.width_upper ha1 (H.hx 2).1 (H.hx 2).2)
  have hh := (abs_le.mp ((Complex.abs_re_le_norm _).trans h)).1
  rw [Complex.sub_re,← neg_div,div_le_iff₀ (by positivity)] at hh
  rw [div_le_iff₀ (by positivity)] at hlow
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (a:ℝ)^2*Real.sqrt a*br (x 2) (a+1))
  linarith only [hh,he',hlow]

end
end FixedRank.PowerEdge

