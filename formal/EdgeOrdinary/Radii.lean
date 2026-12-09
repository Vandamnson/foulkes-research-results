import EdgeWall.Gap

/-! In the ordinary calibration the transverse ratio stays below one.
A large row difference enforces separation on the angular scale. -/
namespace FixedRank.EdgeOrdinary
open Finset CompactEdge

theorem deficit {a : ℕ} {ε q : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hA : ε ≤ q^(a+1)) :
    (a:ℝ)*ε*(1-q) ≤ 1 := by
  have hs : (a:ℝ)*ε ≤ ∑ i ∈ range a, q^i := by
    conv_lhs => rw [← nsmul_eq_mul,← card_range a,← sum_const]
    refine sum_le_sum fun i hi => hA.trans (pow_le_pow_of_le_one hq.le hq1 ?_)
    exact (mem_range.mp hi).le.trans (Nat.le_succ a)
  exact (mul_le_mul_of_nonneg_right hs (sub_nonneg.mpr hq1)).trans
    ((geom_sum_mul_neg q a).le.trans (sub_le_self _ (pow_nonneg hq.le _)))

theorem transverse {ρ ε : ℝ} (hρ : ρ < 1) (hε : 0 < ε) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ q t : ℝ, 0 < q → q ≤ 1 → ε ≤ q^(a+1) →
      0 ≤ t → t ≤ ρ → t/q ≤ (1+ρ)/2 := by
  have hp := sub_pos.mpr hρ
  obtain ⟨N,hN⟩ := exists_nat_gt (2/(ε*(1-ρ)))
  refine ⟨N,?_⟩
  intro a ha q t hq hq1 hA ht htr
  have h := (div_lt_iff₀ (by positivity : 0 < ε*(1-ρ))).mp
    (hN.trans_le (Nat.cast_le.mpr ha))
  have hd := deficit hq hq1 hA
  have hq' : (1+ρ)/2 ≤ q := by
    by_contra! hn
    linarith only [hd,h,mul_le_mul_of_nonneg_left hn.le (mul_nonneg (Nat.cast_nonneg a) hε.le)]
  apply (div_le_iff₀ hq).mpr
  have hr := ht.trans htr
  nlinarith only [htr,sq_nonneg (1-ρ),mul_le_mul_of_nonneg_left hq' (by positivity : 0 ≤ (1+ρ)/2)]

theorem gap_scale {a L q ρ T : ℝ} (ha : 1 ≤ a) (hρ : ρ < 1)
    (hgap : L-1 ≤ 2*a^3*(1-q)/(1-ρ)^3)
    (hwide : (1+2*T/(1-ρ)^3)*(a*Real.sqrt a) ≤ L) :
    T ≤ a*Real.sqrt a*(1-q) := by
  have h0 := zero_lt_one.trans_le ha
  have h1 : 1 ≤ a*Real.sqrt a := one_le_mul_of_one_le_of_one_le ha
    (by simpa using Real.sqrt_le_sqrt ha)
  have hd : 0 < (1-ρ)^3 := pow_pos (sub_pos.mpr hρ) _
  have h : 2*T/(1-ρ)^3*(a*Real.sqrt a) ≤ 2*a^3*(1-q)/(1-ρ)^3 := by
    linarith only [hwide,hgap,h1]
  rw [div_mul_eq_mul_div] at h
  have h' := (div_le_div_iff_of_pos_right hd).mp h
  apply (mul_le_mul_iff_right₀ (by positivity : 0 < 2*(a*Real.sqrt a))).mp
  calc
    _ = 2*T*(a*Real.sqrt a) := by ring
    _ ≤ _ := h'
    _ = _ := by ring_nf; rw [Real.sq_sqrt h0.le]; ring

end FixedRank.EdgeOrdinary
