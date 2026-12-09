import LongEdge.Strip
import LongEdge.Endpoint
import EdgeOrdinary.Radii

namespace FixedRank.LongEdge
open Finset Margin CompactEdge
noncomputable section

theorem slope {a : ℕ} (ha : 0 < a) {c C z q t : ℝ} (hc : 0 < c) (hC : 0 < C)
    (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hr : c*(a:ℝ)^2 ≤ tri a (fun i j => (i:ℝ)*weight z q t i j))
    (hs : tri a (fun i j => (j:ℝ)*weight z q t i j) ≤ C*a) :
    Real.exp (-(2*1)/(c/(C+2))) ≤ q^(a+1) := by
  have hh := (mul_le_mul_of_nonneg_left hr (sub_nonneg.mpr hq1)).trans
    (count_free hz hz1 hq hq1 ht ht1 a)
  refine WideEdge.power_lower_of_pos (a:=a) (b:=a) (B:=1)
    (by positivity : 0 < c/(C+2)) hq hq1 ?_ (by simp) ha
  rw [div_mul_eq_mul_div,← mul_div_assoc,div_le_iff₀ (by positivity)]
  have ha' : (1:ℝ) ≤ a := Nat.one_le_cast.mpr ha
  linarith only [hh,mul_le_mul_of_nonneg_left hs hq.le,mul_le_mul_of_nonneg_left ha' hq.le]

theorem uniform {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ L ε ρ θ : ℝ, 0 < L ∧ 0 < ε ∧ 0 < ρ ∧ ρ < 1 ∧ 0 < θ ∧ θ < 1 ∧
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ z q t : ℝ, 0 < z → z < 1 → 0 < q → q ≤ 1 →
    0 < t → t ≤ 1 → L*a ≤ tri a (weight z q t) →
    c*(a:ℝ)^2 ≤ tri a (fun i j => (i:ℝ)*weight z q t i j) →
    tri a (fun i j => (i:ℝ)*weight z q t i j) ≤ C*(a:ℝ)^2 →
    c*a ≤ tri a (fun i j => (j:ℝ)*weight z q t i j) →
    tri a (fun i j => (j:ℝ)*weight z q t i j) ≤ C*a →
      ε ≤ q^(a+1) ∧ ε ≤ z*t ∧ t ≤ ρ ∧ t/q ≤ ρ ∧ q^a ≤ θ := by
  let p := 2*C/(1+2*C)
  have hp : 0 < p := by unfold p; positivity
  have hp1 : p < 1 := (div_lt_one (by positivity : 0 < 1+2*C)).mpr (by linarith)
  let σ := (1+p)/2
  have hσ : 0 < σ := by unfold σ; positivity
  have hσ1 : σ < 1 := by unfold σ; linarith
  have hθ : p/σ < 1 := (div_lt_one hσ).mpr (by unfold σ; linarith)
  let Q := Real.exp (-(2*1)/(c/(C+2)))
  let U := min (σ/2) (c/8)
  have hQ : 0 < Q := Real.exp_pos _
  have hU : 0 < U := by unfold U; positivity
  obtain ⟨ρ,hρ,hρ1,N,hN⟩ := WideEdge.transverse (2*C) (mul_pos hU hQ)
  obtain ⟨M,hM⟩ := EdgeOrdinary.transverse hρ1 hQ
  refine ⟨C+2/(1-σ),min Q U,(1+ρ)/2,p/σ,add_pos hC (div_pos (by norm_num) (sub_pos.mpr hσ1)),
    lt_min hQ hU,by positivity,by linarith,by positivity,hθ,N+M+2,?_⟩
  intro a ha z q t hz hz1 hq hq1 ht ht1 hm hr hr' hs hs'
  have ha0 : 0 < a := by omega
  have hqA : Q ≤ q^(a+1) := slope ha0 hc hC hz hz1 hq hq1 ht ht1 hr hs'
  have hzσ := force_z ha0 hz hz1 hq hq1 ht ht1 hσ1 hm hs'
  have hqa : q^a ≤ p/σ := (le_div_iff₀ hσ).mpr
    ((mul_le_mul_of_nonneg_left hzσ (pow_nonneg hq.le _)).trans
      (end_bound ha0 hC hz hz1 hq hq1 ht ht1 hr'))
  cases a with
  | zero => omega
  | succ n =>
    have hu : U ≤ z*t := by
      rcases le_total t (1/2) with h | h
      · refine (min_le_right _ _).trans ?_
        have hhi := hs.trans (small_t hz hz1 hq hq1 ht h n)
        rw [Nat.cast_add_one] at hhi
        apply le_of_mul_le_mul_left _ (by positivity : 0 < (n:ℝ)+1)
        linarith only [hhi]
      · refine (min_le_left _ _).trans ?_
        rw [div_eq_mul_one_div]
        exact mul_le_mul hzσ h (by norm_num) hz.le
    have htr : t ≤ ρ := by
      refine hN n (by omega) (z*t) q t (mul_pos hz ht)
        ((mul_le_of_le_one_right hz.le ht1).trans_lt hz1) hq hq1 ht ht1 ?_ ?_
      · exact mul_le_mul hu (hqA.trans (pow_le_pow_of_le_one hq.le hq1 (Nat.le_succ _))) hQ.le
          (mul_pos hz ht).le
      · refine ((shifted_le hz hz1 hq hq1 ht ht1 n).trans hs').trans ?_
        rw [Nat.cast_add_one]
        linarith only [mul_le_mul_of_nonneg_left
          (show (1:ℝ) ≤ n by exact_mod_cast (show 1 ≤ n by omega)) hC.le]
    exact ⟨(min_le_left _ _).trans hqA,(min_le_right _ _).trans hu,by linarith only [hρ1,htr],
      hM (n+1) (by omega) q t hq hq1 hqA ht.le htr,hqa⟩

end
end FixedRank.LongEdge
