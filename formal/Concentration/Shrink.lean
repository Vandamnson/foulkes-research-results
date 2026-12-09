import SourceMode.Extra

/-! Halving the weights of marked source cells shrinks their geometric
partition factors by an exponential in the total halved weight. -/

namespace FixedRank.Concentration
open SourceMode Finset Real

theorem shrink_geom_nonneg {x : ℝ} (hx : 0 ≤ x) (n : ℕ) : 0 ≤ geom n x := by
  unfold geom
  exact Finset.sum_nonneg fun j _ => pow_nonneg hx j

theorem shrink_geom_one_le {x : ℝ} (hx : 0 ≤ x) (n : ℕ) : 1 ≤ geom n x := by
  cases n with
  | zero => simp [geom]
  | succ n =>
    rw [geom_succ x n]
    linarith [mul_nonneg hx (shrink_geom_nonneg hx n)]

theorem shrink_geom_mono {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) (n : ℕ) :
    geom n x ≤ geom n y := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    rw [geom_succ x n, geom_succ y n]
    have h := mul_le_mul hxy ih (shrink_geom_nonneg hx n) (le_trans hx hxy)
    linarith

theorem geom_half {a : ℕ} (ha : 0 < a) {s : ℝ} (hs : 0 ≤ s) (hu : s ≤ 1) :
    geom a (s/2) ≤ Real.exp (-s/4) * geom a s := by
  obtain ⟨n, rfl⟩ : ∃ n, a = n + 1 := ⟨a - 1, by omega⟩
  have hs2 : 0 ≤ s/2 := by linarith
  have hG := shrink_geom_one_le hs n
  have hm := shrink_geom_mono hs2 (by linarith : s/2 ≤ s) n
  have hm2 := mul_le_mul_of_nonneg_left hm hs2
  have he : 1 - s/4 ≤ Real.exp (-s/4) := by
    linarith [Real.add_one_le_exp (-s/4)]
  have hpos : 0 ≤ 1 + s * geom n s := by
    have := mul_nonneg hs (shrink_geom_nonneg hs n)
    linarith
  have h1 := mul_le_mul_of_nonneg_right he hpos
  have k1 : 0 ≤ s * (geom n s - 1) := mul_nonneg hs (by linarith)
  have k2 : 0 ≤ s * geom n s * (1 - s) :=
    mul_nonneg (mul_nonneg hs (by linarith)) (by linarith)
  rw [geom_succ (s/2) n, geom_succ s n]
  nlinarith [hm2, h1, k1, k2]

theorem prod_half {a : ℕ} (ha : 0 < a) {z : ℝ} (ys : List ℝ)
    (hy : ∀ y ∈ ys, 0 ≤ z*y ∧ z*y ≤ 1) :
    (ys.map fun y => geom a (z*(y/2))).prod ≤
      Real.exp (-(z*ys.sum)/4) * (ys.map fun y => geom a (z*y)).prod := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    have hy0 := hy y (by simp)
    have hrest : ∀ t ∈ ys, 0 ≤ z*t ∧ z*t ≤ 1 := fun t ht => hy t (by simp [ht])
    have hi := ih hrest
    have hg : geom a (z*(y/2)) ≤ Real.exp (-(z*y)/4) * geom a (z*y) := by
      have h := geom_half ha hy0.1 hy0.2
      rwa [mul_div_assoc] at h
    have hP : 0 ≤ (ys.map fun t => geom a (z*(t/2))).prod := by
      apply List.prod_nonneg
      intro w hw
      obtain ⟨t, ht, rfl⟩ := List.mem_map.1 hw
      have h0 : 0 ≤ z*(t/2) := by nlinarith [(hrest t ht).1]
      exact shrink_geom_nonneg h0 a
    have hE : Real.exp (-(z*(y + ys.sum))/4) =
        Real.exp (-(z*y)/4) * Real.exp (-(z*ys.sum)/4) := by
      rw [← Real.exp_add]
      congr 1
      ring
    rw [List.map_cons, List.map_cons, List.prod_cons, List.prod_cons, List.sum_cons, hE]
    calc _ ≤ (Real.exp (-(z*y)/4) * geom a (z*y)) *
          (Real.exp (-(z*ys.sum)/4) * (ys.map fun t => geom a (z*t)).prod) :=
          mul_le_mul hg hi hP (mul_nonneg (Real.exp_pos _).le (shrink_geom_nonneg hy0.1 a))
      _ = _ := by ring

end FixedRank.Concentration
