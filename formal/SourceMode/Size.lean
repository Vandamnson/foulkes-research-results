import SourceMode.Basic

/-! Bounds for consecutive complete homogeneous coefficients of an alphabet
containing one letter of weight one and additional weights in [0,1]. -/
namespace FixedRank.SourceMode

private theorem insert_bounds {f : ℕ → ℝ} {S x : ℝ} (hx : 0 ≤ x ∧ x ≤ 1)
    (hp : ∀ i, 0 < f i)
    (hf : ∀ n : ℕ, S*f n ≤ ((n:ℝ)+1)*f (n+1) ∧
      ((n:ℝ)+1)*f (n+1) ≤ (S+n)*f n) (n : ℕ) :
    (S+x)*insertWeight x f n ≤ ((n:ℝ)+1)*insertWeight x f (n+1) ∧
      ((n:ℝ)+1)*insertWeight x f (n+1) ≤ (S+x+n)*insertWeight x f n := by
  let H := insertWeight x f
  change (S+x)*H n ≤ ((n:ℝ)+1)*H (n+1) ∧ ((n:ℝ)+1)*H (n+1) ≤ (S+x+n)*H n
  have step (i : ℕ) : H (i+1) = f (i+1) + x*H i := rfl
  induction n with
  | zero =>
    have h := hf 0
    simp only [Nat.cast_zero, zero_add, one_mul, add_zero] at h ⊢
    change (S+x)*f 0 ≤ f 1 + x*f 0 ∧ f 1 + x*f 0 ≤ (S+x)*f 0
    constructor <;> linarith only [h.1, h.2]
  | succ n ih =>
    have h := hf (n+1)
    simp only [Nat.cast_add_one] at h
    have hH : 0 ≤ H n := (insert_pos hx.1 hp n).le
    have lo : S*H n ≤ ((n:ℝ)+1)*H (n+1) := by
      linarith only [ih.1, mul_nonneg hx.1 hH]
    have up : ((n:ℝ)+1)*H (n+1) ≤ (S+((n:ℝ)+1))*H n := by
      linarith only [ih.2, mul_nonneg (sub_nonneg.mpr hx.2) hH]
    have he : f (n+1) = H (n+1) - x*H n := by linarith only [step n]
    rw [he] at h
    change (S+x)*H (n+1) ≤ (((n+1:ℕ):ℝ)+1)*H (n+1+1) ∧
      (((n+1:ℕ):ℝ)+1)*H (n+1+1) ≤ (S+x+((n+1:ℕ):ℝ))*H (n+1)
    rw [Nat.cast_add_one, step (n+1)]
    constructor
    · linarith only [h.1, mul_le_mul_of_nonneg_left lo hx.1]
    · linarith only [h.2, mul_le_mul_of_nonneg_left up hx.1]

theorem coeffs_bounds {xs : List ℝ} (hg : Good xs) (n : ℕ) :
    total xs * coeffs xs n ≤ ((n:ℝ)+1)*coeffs xs (n+1) ∧
      ((n:ℝ)+1)*coeffs xs (n+1) ≤ (total xs + n)*coeffs xs n := by
  induction xs generalizing n with
  | nil =>
    simp only [total, List.sum_nil, add_zero, coeffs, mul_one]
    constructor <;> linarith only [Nat.cast_nonneg (α := ℝ) n]
  | cons x xs ih =>
    have ht : Good xs := fun y hy => hg y (List.mem_cons_of_mem x hy)
    have hx := hg x (by simp)
    have hs : total (x::xs) = total xs + x := by
      simp only [total, List.sum_cons]
      ring
    rw [hs]
    exact insert_bounds hx (coeffs_pos ht) (ih ht) n

private theorem insert_mono {x : ℝ} {f : ℕ → ℝ} (hx : 0 ≤ x) (h0 : 0 ≤ f 0)
    (hf : Monotone f) : Monotone (insertWeight x f) := by
  apply monotone_nat_of_le_succ
  intro n
  induction n with
  | zero =>
    change f 0 ≤ f 1 + x*f 0
    exact (hf (Nat.zero_le 1)).trans (le_add_of_nonneg_right (mul_nonneg hx h0))
  | succ n ih =>
    change f (n+1) + x*insertWeight x f n ≤
      f (n+1+1) + x*insertWeight x f (n+1)
    exact add_le_add (hf (Nat.le_succ _)) (mul_le_mul_of_nonneg_left ih hx)

theorem coeffs_mono {xs : List ℝ} (hg : Good xs) : Monotone (coeffs xs) := by
  induction xs with
  | nil => exact fun _ _ _ => le_rfl
  | cons x xs ih =>
    have ht : Good xs := fun y hy => hg y (List.mem_cons_of_mem x hy)
    exact insert_mono (hg x (by simp)).1 (coeffs_pos ht 0).le (ih ht)

end FixedRank.SourceMode
