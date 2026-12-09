import Concentration.Fibers
import Concentration.Binary
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Fixing the counts in each fiber leaves independent weighted
multisets there. Thus the total weight of a profile is the product
of its one-fiber characters. -/
namespace FixedRank.Concentration
open Finset
noncomputable section
variable {ι : Type*} [Fintype ι] [DecidableEq ι] {a : ℕ}

def fiberWeight (κ : ι → Type*) [∀ i, Fintype (κ i)] [∀ i, DecidableEq (κ i)]
    (w : (Σ i, κ i) → ℝ) (m : Counts ι a) : ℝ :=
  ∏ i, charSum (fun j => w ⟨i,j⟩) (m.val i).val

theorem profile_sum (κ : ι → Type*) [∀ i, Fintype (κ i)] [∀ i, DecidableEq (κ i)]
    (w : (Σ i, κ i) → ℝ) (a : ℕ) (P : Counts ι a → Prop) [DecidablePred P] :
    (∑ s : Sym (Σ i, κ i) a with P ((splitSym κ a s).1), mass w s.val) =
      ∑ m : Counts ι a with P m, fiberWeight κ w m := by
  let e := splitSym κ a
  let H (m : Counts ι a) (z : (i : ι) → Sym (κ i) (m.val i).val) : ℝ :=
    ∏ i, mass (fun j => w ⟨i,j⟩) (z i).val
  let f (y : Σ m : Counts ι a, (i : ι) → Sym (κ i) (m.val i).val) : ℝ :=
    if P y.1 then H y.1 y.2 else 0
  simp only [sum_filter]
  calc
    _ = ∑ s : Sym (Σ i, κ i) a, f (e s) := by
      refine sum_congr rfl fun s _ => ?_
      by_cases hp : P ((splitSym κ a s).1)
      · simp only [f, e, ite_eq_left hp]
        exact mass_fiber κ w s
      · simp only [f, e, ite_eq_right hp]
    _ = ∑ y, f y := e.sum_comp f
    _ = _ := by
      rw [Fintype.sum_sigma]
      refine sum_congr rfl fun m _ => ?_
      by_cases hp : P m
      · simp only [f, ite_eq_left hp]
        exact (Fintype.prod_sum (fun i (z : Sym (κ i) (m.val i).val) =>
          mass (fun j => w ⟨i,j⟩) z.val)).symm
      · simp [f, hp]

omit [DecidableEq ι] in
theorem geometric_fiber (q : ℝ) (x : ι → ℝ) (b : ι → ℕ) (m : Counts ι a) :
    fiberWeight (fun i => Fin (b i+1)) (fun y => x y.1 * q^y.2.val) m =
      (∏ i, x i^(m.val i).val) * ∏ i, Tilt.realG q (m.val i).val (b i) := by
  unfold fiberWeight
  rw [← prod_mul_distrib]
  exact prod_congr rfl fun i _ => scaled_binary q (x i) (m.val i).val (b i)

end
end FixedRank.Concentration
