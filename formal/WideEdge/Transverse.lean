import Margin.Ternary
import Mathlib.Algebra.Order.Ring.Pow

/-! A lower bound on the weight at the end of the first line, together
with an upper bound on total occupation, forces uniform decay in the
transverse direction. -/
namespace FixedRank.WideEdge
open Finset Margin

private theorem occ_ge {x : ℝ} (hx : 0 ≤ x) (hx1 : x < 1) : x ≤ occ x := by
  rw [occ, le_div_iff₀ (sub_pos.mpr hx1)]
  exact mul_le_of_le_one_right hx (sub_le_self _ hx)

private theorem half_power {L : ℕ} {t : ℝ} (hL : 0 < (L:ℝ)) (ht : 0 < t)
    (h : 1 - 1/(2*(L:ℝ)) < t) : 1/2 ≤ t^L := by
  have hs : (1-t) * (2*(L:ℝ)) < 1 :=
    (lt_div_iff₀ (by positivity : 0 < 2*(L:ℝ))).mp (by linarith only [h])
  have hb := one_add_mul_le_pow (by linarith only [ht] : -2 ≤ t-1) L
  rw [show 1 + (t-1) = t by ring] at hb
  linarith only [hs,hb]

theorem transverse (B : ℝ) {c : ℝ} (hc : 0 < c) :
    ∃ ρ : ℝ, 0 < ρ ∧ ρ < 1 ∧ ∃ N : ℕ, ∀ a : ℕ, N ≤ a →
      ∀ z q t : ℝ, 0 < z → z < 1 → 0 < q → q ≤ 1 → 0 < t → t ≤ 1 →
        c ≤ z*q^(a+1) →
        (∑ j ∈ range (a+1), total q (z*t^j) (a+1-j)) ≤ B*(a:ℝ) → t ≤ ρ := by
  obtain ⟨L,hL⟩ := exists_nat_gt (max 1 (4*B/c))
  have hL1 : 1 < (L:ℝ) := (le_max_left _ _).trans_lt hL
  have hL0 : 0 < (L:ℝ) := zero_lt_one.trans hL1
  have hLc : 4*B < (L:ℝ)*c := (div_lt_iff₀ hc).mp ((le_max_right _ _).trans_lt hL)
  have hd : 0 < 2*(L:ℝ) := by positivity
  have hd' : 1/(2*(L:ℝ)) < 1 := (div_lt_iff₀ hd).mpr (by linarith only [hL1])
  refine ⟨1 - 1/(2*(L:ℝ)), sub_pos.mpr hd', sub_lt_self _ (one_div_pos.mpr hd), 2*L, ?_⟩
  intro a ha z q t hz hz1 hq hq1 ht ht1 hqz htot
  by_contra! hlarge
  have htL := half_power hL0 ht hlarge
  have ha0 : 0 < (a:ℝ) := by
    have h : 0 < L := Nat.cast_pos.mp hL0
    exact Nat.cast_pos.mpr (by omega)
  have hcell (i j : ℕ) : q^i * (z*t^j) ≤ occ (q^i * (z*t^j)) := by
    apply occ_ge (by positivity)
    exact (mul_le_of_le_one_left (show 0 ≤ z*t^j by positivity) (pow_le_one₀ hq.le hq1)).trans_lt
      ((mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1)).trans_lt hz1)
  have hline (j : ℕ) (hj : j ∈ range L) :
      (a:ℝ)/2 * (c/2) ≤ total q (z*t^j) (a+1-j) := by
    have hjL := mem_range.mp hj
    have htj := htL.trans (pow_le_pow_of_le_one ht.le ht1 hjL.le)
    have hlen : (a:ℝ)/2 ≤ ((a+1-j : ℕ) : ℝ) := by
      rw [div_le_iff₀ (by norm_num : (0:ℝ) < 2)]
      exact_mod_cast (show a ≤ (a+1-j)*2 by omega)
    calc
      _ ≤ ((a+1-j : ℕ) : ℝ) * (c/2) := mul_le_mul_of_nonneg_right hlen (by positivity)
      _ = ∑ _i ∈ range (a+1-j), c/2 := by rw [sum_const, card_range, nsmul_eq_mul]
      _ ≤ _ := by
        unfold total
        refine sum_le_sum fun i hi => ?_
        have hia : i ≤ a+1 := (mem_range.mp hi).le.trans (Nat.sub_le _ _)
        have hqi := pow_le_pow_of_le_one hq.le hq1 hia
        have hzi := hqz.trans (mul_le_mul_of_nonneg_left hqi hz.le)
        calc
          c/2 = c*(1/2) := by ring
          _ ≤ z*q^i*t^j := mul_le_mul hzi htj (by norm_num) (by positivity)
          _ = q^i*(z*t^j) := by ring
          _ ≤ _ := hcell i j
  have hcontra : B*(a:ℝ) < ∑ j ∈ range (a+1), total q (z*t^j) (a+1-j) := by
    calc
      _ < (L:ℝ)*((a:ℝ)/2 * (c/2)) := by
        linarith only [mul_lt_mul_of_pos_right hLc ha0]
      _ = ∑ _j ∈ range L, (a:ℝ)/2 * (c/2) := by rw [sum_const, card_range, nsmul_eq_mul]
      _ ≤ ∑ j ∈ range L, total q (z*t^j) (a+1-j) := sum_le_sum hline
      _ ≤ _ := by
        refine sum_le_sum_of_subset_of_nonneg (range_mono (by omega)) ?_
        intro j _ _
        unfold total
        exact sum_nonneg fun i _ => (show 0 ≤ q^i * (z*t^j) by positivity).trans (hcell i j)
  exact hcontra.not_ge htot

end FixedRank.WideEdge
