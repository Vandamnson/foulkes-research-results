import CompactEdge.Means

/-! At equal leading radii, the line of transverse degree zero
accounts for every term of the count except at most the transverse
moment. A finite geometric estimate bounds that moment when t is small. -/
namespace FixedRank.BoundedGain
open Finset CompactEdge Margin
noncomputable section
variable {a m s : ℕ} {z t : ℝ}

theorem count_upper (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hm : tri a (weight z 1 t) = m)
    (hs : tri a (fun i j => (j:ℝ)*weight z 1 t i j) = s) :
    (m:ℝ) ≤ ((a:ℝ)+1)*(z/(1-z)) + s := by
  rw [← hm,← hs,← padded_count (le_refl a),← lines_last]
  let p := fun j : ℕ => total 1 (z*t^j) (a+1-j)
  change ∑ j ∈ range (a+1), p j ≤ ((a:ℝ)+1)*(z/(1-z)) +
    ∑ j ∈ range (a+1), (j:ℝ)*p j
  have h0 : p 0 = ((a:ℝ)+1)*(z/(1-z)) := by
    simp [p,total,occ]
  rw [sum_range_succ' p,sum_range_succ' (fun j => (j:ℝ)*p j),h0,
    Nat.cast_zero,zero_mul,add_zero,add_comm _ (((a:ℝ)+1)*(z/(1-z)))]
  refine add_le_add le_rfl (sum_le_sum fun j _ => ?_)
  exact le_mul_of_one_le_left
    (line_bounds hz hz1 zero_lt_one le_rfl ht ht1 a (j+1)).1
    (by exact_mod_cast Nat.succ_pos j)

theorem weighted_geom (ht : 0 < t) (ht2 : t ≤ 1/2) (a : ℕ) :
    ∑ j ∈ range (a+1), (j:ℝ)*t^j ≤ 4*t := by
  have aux (n : ℕ) : (∑ j ∈ range (n+1), (j:ℝ)*t^j) +
      2*((n:ℝ)+2)*t^(n+1) ≤ 4*t := by
    induction n with
    | zero => simp; linarith
    | succ n ih =>
      have h := mul_le_mul_of_nonneg_left ht2
        (by positivity : 0 ≤ 2*((n:ℝ)+3)*t^(n+1))
      rw [sum_range_succ _ (n+1),Nat.cast_add_one,pow_succ t (n+1)]
      linarith only [ih,h]
  exact le_trans (le_add_of_nonneg_right (by positivity)) (aux a)

theorem small_line (hz : 0 < z) (hz1 : z < 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (ht2 : t ≤ 1/2) (a j : ℕ) (hj : 0 < j) :
    total 1 (z*t^j) (a+1-j) ≤ 2*a*t^j := by
  have hu : z*t^j ≤ t^j := mul_le_of_le_one_left (by positivity) hz1.le
  have htj : t^j ≤ t := by
    obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
    rw [pow_succ]
    exact mul_le_of_le_one_left ht.le (pow_le_one₀ ht.le ht1)
  have ho : occ (z*t^j) ≤ 2*t^j := by
    unfold occ
    refine (div_le_div_of_nonneg_left (by positivity : 0 ≤ z*t^j)
      (by norm_num : (0:ℝ) < 1/2) (by linarith only [hu,htj,ht2] : 1/2 ≤ 1-z*t^j)).trans ?_
    linarith only [hu]
  simp only [total,one_pow,one_mul,sum_const,card_range,nsmul_eq_mul]
  calc
    _ ≤ (a:ℝ)*(2*t^j) := mul_le_mul (by exact_mod_cast (by omega : a+1-j ≤ a))
        ho (div_nonneg (by positivity) (by linarith only [hu,htj,ht2])) (Nat.cast_nonneg _)
    _ = _ := by ring

theorem radius_lower (ha : 1 ≤ a) (hz : 0 < z) (hz1 : z < 1)
    (ht : 0 < t) (ht1 : t ≤ 1)
    (hs : tri a (fun i j => (j:ℝ)*weight z 1 t i j) = s) :
    min (1/2) ((s:ℝ)/(8*a)) ≤ t := by
  rcases le_total (1/2 : ℝ) t with h|h
  · exact (min_le_left _ _).trans h
  refine (min_le_right _ _).trans ?_
  rw [div_le_iff₀ (by positivity : (0:ℝ) < 8*a),← hs,← lines_last]
  calc
    _ ≤ 2*(a:ℝ) * ∑ j ∈ range (a+1), (j:ℝ)*t^j := by
      rw [mul_sum]
      refine sum_le_sum fun j _ => ?_
      by_cases hj : j = 0
      · simp [hj]
      refine (mul_le_mul_of_nonneg_left (small_line hz hz1 ht ht1 h a j
        (Nat.pos_of_ne_zero hj)) (Nat.cast_nonneg j)).trans_eq ?_
      ring
    _ ≤ 2*(a:ℝ)*(4*t) := mul_le_mul_of_nonneg_left (weighted_geom ht h a) (by positivity)
    _ = _ := by ring

end
end FixedRank.BoundedGain
