import CompactEdge.Triangle

/-! The ordered calibration can be chosen to preserve ties in any pair
of row demands. In particular, averaging the first two row demands
gives a unit radius for the first free coordinate. -/
namespace FixedRank.CompactEdge
open Finset Margin Saddle

theorem calibrated {a : ℕ} (ha : 0 < a) (b : ℕ) (l : Fin 3 → ℝ)
    (hl : Antitone l) (hp : ∀ i, 0 < l i) (hs : (∑ i, l i) = (b:ℝ)*a) :
    ∃ (z : ℝ) (x : Fin 3 → ℝ), 0 < z ∧ z < 1 ∧ x 0 = 1 ∧ Antitone x ∧
      (∀ i, 0 < x i ∧ x i ≤ 1) ∧ (∀ i j, l i = l j → x i = x j) ∧
      tri a (weight z (x 1) (x 2)) = b ∧
      tri a (fun i j => (i:ℝ)*weight z (x 1) (x 2) i j) = l 1 ∧
      tri a (fun i j => (j:ℝ)*weight z (x 1) (x 2) i j) = l 2 := by
  obtain ⟨t,ht,hmono,hc,hresponse,hm,hr⟩ := exists_ordinary (n:=2) ha b l hl hp hs
  obtain ⟨⟨hz,hz1⟩,hx,hx0⟩ := radii_bounds (g:=a) ht hmono
  have hw (k : Cell 3 a) : occupation (cost Saddle.weight t k) =
      weight (zOf t) (xOf a t 1) (xOf a t 2) (power k 1) (power k 2) := by
    rw [← radii_occupation ha t k, Fin.prod_univ_three,hx0,one_pow,one_mul,mul_left_comm (zOf t)]
    rfl
  refine ⟨zOf t,xOf a t,hz,hz1,hx0,?_,hx,?_,?_,?_,?_⟩
  · intro i j hij
    exact Real.exp_le_exp.mpr (div_le_div_of_nonneg_right
      (neg_le_neg (sub_le_sub_right (hmono hij) _)) (Nat.cast_nonneg _))
  · intro i j he
    have h : t i = t j := (response_eq_iff ha t hc).mp (by rw [hresponse,hresponse,he])
    simp only [xOf,h]
  · rw [← tri_sum]
    simpa only [hw] using hm
  · rw [← tri_sum]
    simpa only [hw] using hr 1
  · rw [← tri_sum]
    simpa only [hw] using hr 2

end FixedRank.CompactEdge
