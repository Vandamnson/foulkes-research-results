import Separated.Comparison
import Window.Exclusion
import FixedRank.Schur

/-! Comparison away from the walls and faces of the weight simplex.
Combine it with the earlier logarithmic window in a single reduction. -/
namespace FixedRank.Separated
open Sample

theorem schur_separated (d A : ℕ) (hd : 1 ≤ d) {δ : ℝ} (hδ : 0 < δ) :
    ∃ L : ℝ, 0 < L ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ (S T : Finset (Shape (d+1))) (c e : Shape (d+1) → ℤ),
        SchurExpansion a b S c → SchurExpansion b a T e →
        ∀ l : Shape (d+1), IsShape a b l → (∀ i, δ * a * b ≤ (l i:ℝ)) →
          (∀ i j, i < j → L * a * Real.sqrt b ≤ (l i:ℝ) - l j) →
          c l < e l := by
  obtain ⟨L,hL,N,hN⟩ := separated d A hd hδ
  refine ⟨L,hL,N,?_⟩
  intro a b ha hab hb S T c e hc he l hl hi hg
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hc hl, ← schur_extraction he hl']
  exact hN a b ha hab hb l hl hi hg

def remaining {d : ℕ} (A : ℕ) (B δ L : ℝ) (x : Sample d) : Prop :=
  x.Outside A B ∧ (A*x.a < x.b ∨
    (∃ i, (x.l i:ℝ) < δ * x.a * x.b) ∨
    ∃ i j, i < j ∧ (x.l i:ℝ) - x.l j < L * x.a * Real.sqrt x.b)

theorem restrict_to_remaining (d A : ℕ) (B : ℝ) {δ : ℝ} (hδ : 0 < δ) :
    ∃ L : ℝ, 0 < L ∧ ((¬ Escape (Failing (Outside (d := d) A B)) Sample.a r s) ↔
      ¬ Escape (Failing (remaining (d := d) A B δ L)) Sample.a r s) := by
  obtain ⟨L,hL,N,hN⟩ := separated (d+1) A (by omega) hδ
  refine ⟨L,hL,restrict_escape ⟨N,?_⟩⟩
  intro x hx
  constructor
  · rintro ⟨hu,hbad⟩
    have ha : x.Admissible := hu.1.1.1.1.1
    refine ⟨⟨hu,?_⟩,hbad⟩
    by_contra! h
    have he := hN x.a x.b hx ha.2.1 h.1 x.l ha.2.2.1 h.2.1 h.2.2
    exact hbad ((compare_iff_increment ha.2.1.le x.l).mp he.le)
  · exact fun h => ⟨h.1.1,h.2⟩

theorem schur_iff_no_remaining_escape (A : ℕ) {δ : ℝ} (hδ : 0 < δ) :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ∀ B : ℝ, 0 ≤ B → ∀ L : ℝ, 0 < L →
        ¬ Escape (Failing (remaining (d := d) A B δ L)) Sample.a r s := by
  rw [schur_iff_no_outside_escape A]
  constructor
  · intro h d B hB L _
    rw [← bounded_iff_no_escape]
    obtain ⟨N,hN⟩ := (bounded_iff_no_escape _ _ _ _).mpr (h d B hB)
    exact ⟨N, fun x hx hbad => hN x hx ⟨hbad.1.1,hbad.2⟩⟩
  · intro h d B hB
    obtain ⟨L,hL,he⟩ := restrict_to_remaining d A B hδ
    exact he.mpr (h d B hB L hL)

end FixedRank.Separated
