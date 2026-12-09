import Window.Logarithmic
import Reduction.Boundary

/-! An exact reduction of the fixed-rank statement. For any fixed bound
on the degree ratio, a counterexample sequence can be restricted to
partitions outside the logarithmic window or to larger ratios. -/
namespace FixedRank
open Sample

def Sample.Outside {d : ℕ} (A : ℕ) (B : ℝ) (x : Sample d) : Prop :=
  x.Unresolved ∧ (A*x.a < x.b ∨
    ((x.b:ℝ)*Moments.variance (d+3) x.a) * (Real.log x.a - B) <
      ∑ i, ((x.l i:ℝ) - (x.b:ℝ)*x.a/((d+3:ℕ):ℝ))^2)

theorem restrict_to_outside (d A : ℕ) :
    ∃ B : ℝ, 0 ≤ B ∧ ((¬ Escape (Failing (@Unresolved d)) Sample.a r s) ↔
      ¬ Escape (Failing (Outside (d := d) A B)) Sample.a r s) := by
  obtain ⟨B,hB,N,hN⟩ := Window.logarithmic_window (d+1) A (by omega)
  refine ⟨B,hB,restrict_escape ⟨N,?_⟩⟩
  intro x hx
  constructor
  · rintro ⟨hu,hbad⟩
    have ha : x.Admissible := hu.1.1.1.1
    refine ⟨⟨hu,or_iff_not_imp_left.mpr ?_⟩,hbad⟩
    intro h
    by_contra! hc
    have he := hN x.a x.b hx ha.2.1 (le_of_not_gt h) x.l ha.2.2.1 hc
    exact hbad ((compare_iff_increment ha.2.1.le x.l).mp he.le)
  · exact fun h => ⟨h.1.1,h.2⟩

theorem schur_iff_no_outside_escape (A : ℕ) :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ∀ B : ℝ, 0 ≤ B →
        ¬ Escape (Failing (Outside (d := d) A B)) Sample.a r s := by
  rw [schur_iff_no_unresolved_escape]
  constructor
  · intro h d B _
    rw [← bounded_iff_no_escape]
    obtain ⟨N,hN⟩ := ((bounded_iff_no_escape _ _ _ _).mpr (h d))
    exact ⟨N, fun x hx hbad => hN x hx ⟨hbad.1.1,hbad.2⟩⟩
  · intro h d
    obtain ⟨B,hB,he⟩ := restrict_to_outside d A
    exact he.mpr (h d B hB)

end FixedRank
