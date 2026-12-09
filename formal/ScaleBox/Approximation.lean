import ScaleBox.Cubic

namespace FixedRank.ScaleBox
open Finset Tilt CompactEdge EdgeNormal Conditioned Extraction
open Concentration (Letters)
noncomputable section

theorem triangle {a : ℕ} {z q t K : ℝ} (hz : 0 < z) (hz2 : z ≤ 1/2)
    (hq : 0 < q) (hq1 : q ≤ 1) (ht : 0 < t) (ht1 : t ≤ 1)
    (hk : z*br t (a+1) ≤ K) (x y w : ℝ) :
    tri a (fun i j => cubic (weight z q t i j)*|angle x y w i j|^3) ≤
      ((a:ℝ)+1)*(6168*K*(span a (br t (a+1)) x y w)^3) := by
  let J := br t (a+1)
  let D := span a J x y w
  have hj : 0 ≤ J := MovingScale.br_nonneg ht _
  have hd : 0 ≤ D := span_nonneg _ hj _ _ _
  have hw : J*|w| ≤ D := le_add_of_nonneg_left (by positivity)
  have h := cubic_sum ht ht1 hz hd rfl hk hw
  rw [tri_swap,tri]
  calc
    _ ≤ ∑ _i ∈ range (a+1), 6168*K*D^3 := by
      refine sum_le_sum fun i hi => ?_
      refine le_trans ?_ h
      refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg
        (range_mono (Nat.sub_le (a+1) i)) (fun j _ _ => by positivity))
      refine sum_le_sum fun j _ => ?_
      have hh := (cell hz hz2 hq hq1 ht ht1 i j).2.2
      exact mul_le_mul hh (angle_bound (Nat.le_of_lt_succ (mem_range.mp hi)) j hj x y w)
        (by positivity) (by positivity)
    _ = _ := by rw [sum_const,card_range,nsmul_eq_mul,Nat.cast_add_one]

theorem approximation {a : ℕ} {z K : ℝ} {x φ : Fin 3 → ℝ}
    (hz : 0 < z) (hz2 : z ≤ 1/2) (hx0 : x 0 = 1) (hx : ∀ i, 0 < x i ∧ x i ≤ 1)
    (hk : z*br (x 2) (a+1) ≤ K) (hφ : φ 0 = 0) (α : ℝ) :
    ‖wave (-linear a z (x 1) (x 2) α (φ 1) (φ 2)) * joint a z x φ α -
      (Real.exp (-quad a z (x 1) (x 2) α (φ 1) (φ 2)/2):ℂ)‖ ≤
      (86352*K)*((a:ℝ)+1)*(span a (br (x 2) (a+1)) α (φ 1) (φ 2))^3 := by
  have he := triangle hz hz2 (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 hk α (φ 1) (φ 2)
  have hm (v : Letters 1 a) : 0 ≤ atLetter (weight z (x 1) (x 2)) v :=
    (cell hz hz2 (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 _ _).1
  rw [sum_letters] at he
  rw [identity a z α x φ hx0 hφ,quad,sum_letters]
  refine (product_error univ (atLetter (weight z (x 1) (x 2)))
    (atLetter (angle α (φ 1) (φ 2))) (fun v _ => hm v)).trans ?_
  exact (mul_le_mul_of_nonneg_left he (by norm_num : (0:ℝ) ≤ 14)).trans_eq (by ring)

end
end FixedRank.ScaleBox
