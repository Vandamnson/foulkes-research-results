import MovingScale.Gap
import Mathlib.Algebra.Order.Floor.Ring

/-! The effective geometric width contains a rectangular set of cells
with comparable weights. -/
namespace FixedRank.ScaleBox
open Finset Tilt
noncomputable section

theorem select {a : ℕ} (ha : 8 ≤ a) {t : ℝ} (ht : 0 < t) (ht1 : t ≤ 1)
    (hw : 8 ≤ br t (a+1)) :
    ∃ m n : ℕ, 2 ≤ m ∧ 2 ≤ n ∧ m+n ≤ a+1 ∧
      (a:ℝ) ≤ 8*m ∧ br t (a+1) ≤ 8*n ∧ ∀ j < n, 1/2 ≤ t^j := by
  let J := br t (a+1)
  let n := ⌊J/4⌋₊
  have hj : J ≤ (a:ℝ)+1 := by
    unfold J br
    simpa using sum_le_sum (s:=range (a+1)) (f:=fun i => t^i) (g:=fun _ => (1:ℝ))
      (fun _ _ => pow_le_one₀ ht.le ht1)
  have hj0 : 8 ≤ J := hw
  have hn : (n:ℝ) ≤ J/4 := Nat.floor_le (by linarith)
  have hn' : J/4 < (n:ℝ)+1 := Nat.lt_floor_add_one _
  have h2 : 2 ≤ n := by
    have : (1:ℝ) < n := by linarith
    exact_mod_cast this
  have h4 : 4*n ≤ a+1 := by
    have : (4:ℝ)*n ≤ (a:ℝ)+1 := by linarith
    exact_mod_cast this
  refine ⟨a/2,n,by omega,h2,by omega,?_,by linarith,?_⟩
  · exact_mod_cast (show a ≤ 8*(a/2) by omega)
  intro j hjn
  have hjn' := (Nat.cast_le.mpr hjn.le : (j:ℝ) ≤ n)
  have hd : (1-t)*J ≤ 1 := MovingScale.deficit ht a
  have h := mul_le_mul_of_nonneg_left (show (j:ℝ) ≤ J/4 by linarith) (sub_nonneg.mpr ht1)
  have hb := one_add_mul_le_pow (by linarith : -2 ≤ t-1) j
  rw [show 1+(t-1) = t by ring] at hb
  linarith only [hb,hd,h]

theorem clip {x y : ℝ} (hx : 0 ≤ x) (h : x ≤ 8*y) (w : ℝ) :
    min ((x*w)^2) 1 ≤ 64 * min ((y*w)^2) 1 := by
  rcases le_total ((y*w)^2) 1 with hs|hs
  · rw [min_eq_left hs]
    refine (min_le_left _ _).trans ?_
    linarith only [mul_le_mul_of_nonneg_right (pow_le_pow_left₀ hx h 2) (sq_nonneg w)]
  · rw [min_eq_right hs]
    exact (min_le_right _ _).trans (by norm_num)

end
end FixedRank.ScaleBox
