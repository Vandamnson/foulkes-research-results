import PowerEdge.Bounds
import MovingScale.Data
import Abundance.Magnitude

namespace FixedRank.PowerEdge
open CompactEdge Conditioned EdgeWall Shells Extraction Finset _root_.FixedRank.Tilt
noncomputable section

theorem recover {a m : ℕ} {l : Shape 2} (hl : IsShape m a l)
    {z : ℝ} {x : Fin 3 → ℝ} (hz : 0 < z) (hz1 : z < 1)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (htie : x 0 = x 1)
    (ht : Real.exp (-(a:ℝ)) ≤ (average 3 (corrected a m l z x swaps)).re) :
    Real.exp (-(a:ℝ)) ≤ z^m * (coeff m a l : ℝ) := by
  have hi : Real.exp (-(a:ℝ)) ≤ (integral m a l z x).re := by
    rw [← joint_correction hl hz hz1 hx swaps swaps_nonempty (swaps_fix htie)]
    exact ht
  rw [joint_integral hl hz hz1 hx,← Complex.ofReal_intCast,← Complex.ofReal_mul,
    ← Complex.ofReal_mul,Complex.ofReal_re] at hi
  have hpre : prefactor a z x ≤ 1 := by
    unfold prefactor
    exact prod_le_one₀ (fun v _ => (sub_pos.mpr (weightParam_bounds hz hz1 hx v).2).le)
      (fun v _ => sub_le_self _ (weightParam_bounds hz hz1 hx v).1.le)
  have hnn : 0 ≤ (coeff m a l : ℝ) := by exact_mod_cast coeff_nonneg hl
  exact hi.trans (mul_le_mul (mul_le_of_le_one_left (pow_nonneg hz.le _) hpre)
    (mul_le_of_le_one_left hnn (Abundance.mon_le_one l hx))
    (mul_nonneg (mon_pos x l (fun i => (hx i).1)).le hnn) (pow_nonneg hz.le _))

theorem last_cost {a m : ℕ} (ha : 0 < a) {z q t B K s : ℝ} (hm : (m:ℝ) ≤ B*a)
    (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hk : z*br t (a+1) ≤ K) (hcount : tri a (weight z q t) = m)
    (hj : tri a (fun i j => (j:ℝ)*weight z q t i j) = s)
    (hs : s ≤ (a:ℝ)*m) : z*(s/a) ≤ 2*B*K := by
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha
  have hB := nonneg_of_mul_nonneg_left ((Nat.cast_nonneg m).trans hm) ha0
  have h := last_moment hz hz1 hq hq1 ht ht1 a
  rw [hj,hcount] at h
  have he := MovingScale.width_floor ht ht1 hs h (Nat.cast_nonneg m)
  rw [← mul_div_assoc,div_le_iff₀ ha0]
  calc
    _ ≤ z*(2*(m:ℝ)*br t (a+1)) := mul_le_mul_of_nonneg_left he hz.le
    _ ≤ z*(2*(B*a)*br t (a+1)) := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hm (by norm_num))
        (MovingScale.br_nonneg ht _)) hz.le
    _ = (2*B*(z*br t (a+1)))*a := by ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hk (by positivity)) ha0.le

/-- Lower bound for a partition whose two largest parts differ by at most one. -/
theorem balanced {B : ℝ} (hB : 0 < B) :
    ∃ D K u : ℝ, 0 < D ∧ 0 < K ∧ 0 < u ∧ u ≤ 1 ∧ ∃ N : ℕ,
    ∀ a b : ℕ, N ≤ a → 3*a ≤ b → (b:ℝ) ≤ B*a →
    ∀ l : Shape 2, IsShape b a l → l 0 ≤ l 1+1 →
      D*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ u*(a:ℝ)^2 →
      ∃ z : ℝ, 0 < z ∧ z ≤ 1 ∧ z*((l 2:ℝ)/a) ≤ K ∧
        Real.exp (-(a:ℝ)) ≤ z^b * (coeff b a l : ℝ) := by
  obtain ⟨ε,K,u,he,hK,hu,hd⟩ := MovingScale.data hB zero_lt_one
  obtain ⟨D,hD,hN⟩ := hd 1 8 zero_lt_one le_rfl (by norm_num)
  obtain ⟨N,hG⟩ := grouped he hK (half_pos he) 4
  refine ⟨D,2*B*K,min u 1,hD,by positivity,lt_min hu zero_lt_one,min_le_right _ _,N+1,?_⟩
  intro a b ha hab hb l hl hclose h2 h3
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hl' : IsShape a b l := ⟨hl.1,hl.2.trans (Nat.mul_comm b a)⟩
  have h1 : 1*(a:ℝ)^2 ≤ l 1 := by
    rw [one_mul]
    have hs := hl.2
    rw [Fin.sum_univ_three] at hs
    have h12 := hl.1 (by decide : (1:Fin 3) ≤ 2)
    have hh := Nat.mul_le_mul_right a hab
    rw [Nat.mul_assoc] at hh
    exact_mod_cast (show a^2 ≤ l 1 by rw [sq]; omega)
  have hw : width l ≤ 2 := by
    have h : (l 0:ℝ) ≤ l 1+1 := by exact_mod_cast hclose
    unfold width
    linarith only [h]
  have hh : width l^2 ≤ 4*(a:ℝ)^3 := by
    have hh' := pow_le_pow_left₀ (zero_le_one.trans (width_ge l hl.1)) hw 2
    linarith only [hh',one_le_pow₀ (Nat.one_le_cast.mpr ha1 : (1:ℝ) ≤ a) (n:=3)]
  let m := ((l 0:ℝ)+l 1)/2
  let d : Fin 3 → ℝ := ![m,m,(l 2:ℝ)]
  have h01 : (l 1:ℝ) ≤ l 0 := by exact_mod_cast hl.1 (by decide : (0:Fin 3) ≤ 1)
  have h12 : (l 2:ℝ) ≤ l 1 := by exact_mod_cast hl.1 (by decide : (1:Fin 3) ≤ 2)
  have hm : (l 1:ℝ) ≤ m := by unfold m; linarith
  have hdm : (l 2:ℝ) ≤ m := h12.trans hm
  have hpos : 0 < (l 2:ℝ) := lt_of_lt_of_le (mul_pos hD
    (Nat.cast_pos.mpr (by omega : 0 < a))) h2
  have ho : Antitone d := by
    intro i j hij
    fin_cases i <;> fin_cases j <;> first | exact le_rfl | exact hdm | exact False.elim (by revert hij; decide)
  have hp : ∀ i, 0 < d i := by
    intro i
    fin_cases i <;> first | exact hpos | exact hpos.trans_le hdm
  have hs : (∑ i, d i) = (b:ℝ)*a := by
    rw [Fin.sum_univ_three]
    change m + m + (l 2:ℝ) = _
    have he := hl'.2
    rw [Fin.sum_univ_three] at he
    have he' : (l 0:ℝ)+l 1+l 2 = (a:ℝ)*b := by exact_mod_cast he
    unfold m
    linarith
  obtain ⟨z,x,hz,hz2,hx0,_,hx,htie,hq,hJ,hzJ,hk',hsep,hcount,hi,hj,_,_⟩ :=
    hN a b ha1 (by omega) hb d ho hp hs (h1.trans hm) h2
      (h3.trans (mul_le_mul_of_nonneg_right (min_le_left _ _) (sq_nonneg _)))
  have hz1 := hz2.trans_lt (by norm_num : (1:ℝ)/2 < 1)
  have hx1 : x 1 = 1 := (htie 1 0 rfl).trans hx0
  have ht : (l 2:ℝ) ≤ (a:ℝ)*b := by
    have hs' := hl'.2
    rw [Fin.sum_univ_three] at hs'
    exact_mod_cast (show l 2 ≤ a*b by omega)
  refine ⟨z,hz,hz1.le,last_cost ha1 hb hz hz1 (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2
    hk' hcount hj ht,?_⟩
  apply recover hl hz hz1 hx (hx0.trans hx1.symm)
  simpa only [neg_one_mul] using
    (hG a b (by omega) l hl.1 z x ⟨hz,hz2,hx0,hx,hq,hJ,hzJ,hk',hsep⟩ hx1 hh hcount hi hj)

end
end FixedRank.PowerEdge
