import Extraction.Full
import Concentration.Character

/-! Collapsed monomial weights. A letter of `Concentration.Letters d g` expands to a
full shape of total mass `g` by prepending the complementary exponent. The monomial
of that shape is its basis weight, and the multiplicative mass of a multiset of
letters is the monomial of the summed full shapes. On the diagonal point
`Fin.cons 1 (Fin.cons q y)` the basis weight is the letter weight. -/

namespace FixedRank.Extraction
open Finset
noncomputable section

/-- The monomial `∏ i, x i ^ l i`. -/
def mon {d : ℕ} (x : Fin (d+1) → ℝ) (l : Shape d) : ℝ := ∏ i, x i ^ (l i)

theorem mon_zero {d : ℕ} (x : Fin (d+1) → ℝ) : mon x (0 : Shape d) = 1 := by
  unfold mon
  exact Finset.prod_eq_one (fun i _ => pow_zero (x i))

theorem mon_add {d : ℕ} (x : Fin (d+1) → ℝ) (l m : Shape d) :
    mon x (l + m) = mon x l * mon x m := by
  unfold mon
  rw [← Finset.prod_mul_distrib]
  exact Finset.prod_congr rfl (fun i _ => pow_add (x i) (l i) (m i))

theorem mon_pos {d : ℕ} (x : Fin (d+1) → ℝ) (l : Shape d) (hx : ∀ i, 0 < x i) :
    0 < mon x l := by
  unfold mon
  exact Finset.prod_pos (fun i _ => pow_pos (hx i) (l i))

theorem mon_nonneg {d : ℕ} (x : Fin (d+1) → ℝ) (l : Shape d) (hx : ∀ i, 0 ≤ x i) :
    0 ≤ mon x l := by
  unfold mon
  exact Finset.prod_nonneg (fun i _ => pow_nonneg (hx i) (l i))

/-- The weight of a letter: the monomial of its expanded full shape. -/
def basisWeight {d g : ℕ} (x : Fin (d+2) → ℝ) (v : Concentration.Letters d g) : ℝ :=
  mon x (expandLetter v)

theorem mass_map_basisWeight {d g : ℕ} (x : Fin (d+2) → ℝ)
    (t : Multiset (Concentration.Letters d g)) :
    Concentration.mass (basisWeight x) t = mon x ((t.map expandLetter).sum) := by
  refine Multiset.induction_on t ?_ ?_
  · simp [Concentration.mass, mon_zero]
  · intro v s ih
    rw [Concentration.mass_cons, Multiset.map_cons, Multiset.sum_cons, mon_add, ih]
    rfl

theorem mass_fullSum {d g : ℕ} (x : Fin (d+2) → ℝ) {a : ℕ}
    (s : Sym (Concentration.Letters d g) a) :
    Concentration.mass (basisWeight x) s.val = mon x (fullSum s) :=
  mass_map_basisWeight x s.val

theorem basisWeight_diag {d g : ℕ} (q : ℝ) (y : Fin d → ℝ) (v : Concentration.Letters d g) :
    basisWeight (Fin.cons (1 : ℝ) (Fin.cons q y : Fin (d+1) → ℝ) : Fin (d+2) → ℝ) v =
      Concentration.letterWeight q y v := by
  unfold basisWeight mon Concentration.letterWeight
  rw [Fin.prod_univ_succ, Fin.prod_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, one_pow, one_mul, expandLetter_succ]

end

end FixedRank.Extraction
