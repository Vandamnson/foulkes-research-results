import DoubleEuler.Rectangle

/-! Telescope the costs of successive coordinates. At each step the
sum of the earlier radii is bounded by a product of geometric sums. -/
namespace FixedRank.ManyEuler
open Finset DoubleEuler
noncomputable section
variable {d k : ℕ}

def radius (D : Fin d → ℕ) (i : Fin d) : ℝ := Real.exp (-1/(D i:ℝ))

def volume (D : Fin d → ℕ) : ℝ := ∏ i, ((D i:ℝ)+1)

def activity (D : Fin d → ℕ) (z : Fin d → Fin (k+1)) : ℝ :=
  ∏ i, radius D i ^ (z i).val

theorem radius_pos (D : Fin d → ℕ) (i : Fin d) : 0 < radius D i := Real.exp_pos _

theorem radius_lt {D : Fin d → ℕ} (hD : ∀ i, 0 < D i) (i : Fin d) :
    radius D i < 1 :=
  Real.exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) (Nat.cast_pos.mpr (hD i)))

theorem activity_pos (D : Fin d → ℕ) (z : Fin d → Fin (k+1)) : 0 < activity D z :=
  prod_pos fun i _ => pow_pos (radius_pos D i) _

theorem activity_le {D : Fin d → ℕ} (hD : ∀ i, 0 < D i) (z : Fin d → Fin (k+1)) :
    activity D z ≤ 1 := by
  exact prod_le_one₀ (fun i _ => (pow_pos (radius_pos D i) _).le)
    (fun i _ => pow_le_one₀ (radius_pos D i).le (radius_lt hD i).le)

theorem activity_sum {D : Fin d → ℕ} (hD : ∀ i, 0 < D i) (k : ℕ) :
    ∑ z : Fin d → Fin (k+1), activity D z ≤ volume D := by
  unfold activity volume
  rw [← Fintype.prod_sum (κ:=fun _ => Fin (k+1)) (fun i j => radius D i ^ j.val)]
  exact prod_le_prod₀ (fun i _ => sum_nonneg fun j _ => (pow_pos (radius_pos D i) _).le)
    fun i _ => powers (Nat.cast_pos.mpr (hD i)) rfl k

theorem line {x : ℝ} {D : ℕ} (hd : 0 < D) (hx : 0 ≤ x) (hx' : x ≤ 1)
    (a k : ℕ) :
    ∏ j : Fin (k+1), geom a (x*Real.exp (-1/(D:ℝ))^j.val) ≤
      geom a x * Real.exp (x*(4*D)) := by
  have hu : Real.exp (-1/(D:ℝ)) < 1 :=
    Real.exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) (Nat.cast_pos.mpr hd))
  exact (geom_row (Real.exp_pos _) hu hx hx' a k).trans
    (mul_le_mul_of_nonneg_left (row_le (Nat.cast_pos.mpr hd) rfl hu hx hx' k) (geom_nonneg hx _))

theorem split {D : Fin (d+1) → ℕ} (a k : ℕ) :
    ∏ z : Fin (d+1) → Fin (k+1), geom a (activity D z) =
      ∏ z : Fin d → Fin (k+1), ∏ j : Fin (k+1),
        geom a (activity (fun i => D i.succ) z * radius D 0 ^ j.val) := by
  let e := Fin.consEquiv (fun _ : Fin (d+1) => Fin (k+1))
  rw [← Equiv.prod_comp e (fun z => geom a (activity D z)),Fintype.prod_prod_type_right]
  refine prod_congr rfl fun z _ => prod_congr rfl fun j _ => ?_
  change geom a (activity D (Fin.cons j z)) = _
  simp only [activity,Fin.prod_univ_succ,Fin.cons_zero,Fin.cons_succ,radius]
  rw [mul_comm]

end
end FixedRank.ManyEuler
