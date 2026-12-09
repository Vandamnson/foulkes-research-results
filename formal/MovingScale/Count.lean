import CompactEdge.Means
import Tilt.Brackets

namespace FixedRank.MovingScale

theorem weighted_triangle (f : ℕ → ℝ) (hf : Antitone f) (hp : ∀ i, 0 ≤ f i) (n : ℕ) :
    (n:ℝ) * (∑ i ∈ Finset.range n, f i) ≤
      2 * ∑ i ∈ Finset.range n, (((n-i:ℕ):ℝ) * f i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have key : ∑ i ∈ Finset.range (n+1), (((n+1-i:ℕ):ℝ) * f i)
        = ∑ i ∈ Finset.range n, (((n-i:ℕ):ℝ) * f i) + ∑ i ∈ Finset.range n, f i + f n := by
      rw [Finset.sum_range_succ, ← Finset.sum_add_distrib]
      congr 1
      · apply Finset.sum_congr rfl
        intro i hi
        have hi' : i < n := Finset.mem_range.mp hi
        have h : n + 1 - i = (n - i) + 1 := by omega
        rw [h, Nat.cast_succ]
        ring
      · simp
    have hb : (n:ℝ) * f n ≤ ∑ i ∈ Finset.range n, f i := by
      calc
        _ = ∑ _i ∈ Finset.range n, f n := by simp
        _ ≤ _ := Finset.sum_le_sum fun i hi => hf (Finset.mem_range.mp hi).le
    rw [key, Finset.sum_range_succ]
    push_cast
    linarith only [ih,hb,hp n]

open Finset Tilt CompactEdge Margin

theorem width_count {z q t : ℝ} (hz : 0 < z) (hz1 : z < 1) (hq : 0 < q) (hq1 : q ≤ 1)
    (ht : 0 < t) (ht1 : t ≤ 1) (a : ℕ) :
    q^(a+1) * z * ((a:ℝ)+1) * br t (a+1) ≤ 2 * tri a (weight z q t) := by
  have hf : Antitone (fun j : ℕ => t^j) :=
    fun _ _ hij => pow_le_pow_of_le_one ht.le ht1 hij
  have h := weighted_triangle _ hf (fun j => pow_nonneg ht.le j) (a+1)
  rw [Nat.cast_add_one] at h
  have he := mul_le_mul_of_nonneg_left h (show 0 ≤ q^(a+1)*z by positivity)
  unfold br tri
  rw [mul_assoc (q^(a+1)*z)]
  refine he.trans ?_
  rw [mul_left_comm _ 2, mul_sum]
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  refine sum_le_sum fun j _ => ?_
  have hx' : q^(a+1)*z*(((a+1-j:ℕ):ℝ)*t^j) =
      ∑ _i ∈ range (a+1-j), q^(a+1)*z*t^j := by
    rw [sum_const, card_range,nsmul_eq_mul]
    ring
  rw [hx']
  refine sum_le_sum fun i hi => ?_
  have hn := (mem_range.mp hi).le.trans (Nat.sub_le _ _)
  have hle := mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one hq.le hq1 hn)
    (show 0 ≤ z*t^j by positivity)
  rw [mul_assoc]
  refine hle.trans ?_
  have hx := (mul_le_of_le_one_left (by positivity : 0 ≤ z*t^j) (pow_le_one₀ hq.le hq1 (n:=i))).trans
    (mul_le_of_le_one_right hz.le (pow_le_one₀ ht.le ht1))
  rw [weight,occ,le_div_iff₀ (sub_pos.mpr (hx.trans_lt hz1))]
  exact mul_le_of_le_one_right (by positivity) (sub_le_self _ (by positivity))

end FixedRank.MovingScale
