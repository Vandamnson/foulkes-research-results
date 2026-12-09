import Grouping.Uniform
import Reduction.Boundary
import FixedRank.Schur

/-! Strict interior comparison and an exact two-case reduction.
A cofinal family of failures must have unbounded degree ratios, or
bounded degree ratios and a last row of vanishing relative size. -/
namespace FixedRank.Grouping
open Sample

theorem schur_interior (d A : ℕ) (hd : 1 ≤ d) {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ (S T : Finset (Shape (d+1))) (c e : Shape (d+1) → ℤ),
        SchurExpansion a b S c → SchurExpansion b a T e →
        ∀ l : Shape (d+1), IsShape a b l → (∀ i, δ * a * b ≤ (l i:ℝ)) →
          c l < e l := by
  obtain ⟨N,hN⟩ := interior d A hd hδ
  refine ⟨N,?_⟩
  intro a b ha hab hb S T c e hc he l hl hi
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hc hl, ← schur_extraction he hl']
  exact hN a b ha hab hb l hl hi

def candidate (d n : ℕ) (x : Sample d) : Prop :=
  Failing Unresolved x ∧ n ≤ x.a

def largeRatio (d : ℕ) : Prop :=
  CofinalFamily fun n x => candidate d n x ∧ n*x.a < x.b

def smallRow (d A : ℕ) : Prop :=
  CofinalFamily fun n x => (candidate d n x ∧ x.b ≤ A*x.a) ∧
    n * x.l (Fin.last (d+2)) < x.a*x.b

theorem cases_of_failure {d : ℕ} (h : CofinalFamily (candidate d)) :
    largeRatio d ∨ ∃ A : ℕ, 0 < A ∧ smallRow d A := by
  have down : ∀ {n m x}, n ≤ m → candidate d m x → candidate d n x :=
    fun hnm hx => ⟨hx.1,hnm.trans hx.2⟩
  rcases splitRate (candidate d) h down Sample.a Sample.b with hu | ⟨A,hA,ha⟩
  · exact Or.inl hu
  right
  refine ⟨A,hA,?_⟩
  let P := fun n (x : Sample d) => candidate d n x ∧ x.b ≤ A*x.a
  have down' : ∀ {n m x}, n ≤ m → P m x → P n x := fun hnm hx => ⟨down hnm hx.1,hx.2⟩
  rcases splitRate P ha down' (fun x => x.l (Fin.last (d+2))) (fun x => x.a*x.b) with
    hs | ⟨k,hk,hk'⟩
  · exact hs
  have hk0 : 0 < (k:ℝ) := Nat.cast_pos.mpr hk
  obtain ⟨N,hN⟩ := interior (d+1) A (by omega) (one_div_pos.mpr hk0)
  obtain ⟨x,⟨⟨⟨hx,hbad⟩,hn⟩,hb⟩,hlast⟩ := hk' N
  have had : x.Admissible := hx.1.1.1.1
  have hrow (i) : (1/(k:ℝ)) * x.a * x.b ≤ (x.l i:ℝ) := by
    have hnat := hlast.trans (Nat.mul_le_mul_left k (had.2.2.1.1 (Fin.le_last i)))
    rw [one_div, mul_assoc, inv_mul_le_iff₀ hk0]
    exact_mod_cast hnat
  have hlt := hN x.a x.b hn had.2.1 hb x.l had.2.2.1 hrow
  exact (hbad ((compare_iff_increment had.2.1.le x.l).mp hlt.le)).elim

theorem schur_iff_no_boundary_failure :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔
      ∀ d : ℕ, ¬ largeRatio d ∧ ∀ A : ℕ, 0 < A → ¬ smallRow d A := by
  rw [schur_iff_no_unresolved_escape]
  apply forall_congr'
  intro d
  rw [← bounded_iff_no_escape]
  constructor
  · rintro ⟨N,hN⟩
    constructor
    · intro h
      obtain ⟨x,⟨hx,hn⟩,_⟩ := h N
      exact hN x hn hx
    · intro A _ h
      obtain ⟨x,⟨⟨hx,hn⟩,_⟩,_⟩ := h N
      exact hN x hn hx
  · rintro ⟨hu,hs⟩
    by_contra hn
    have h : CofinalFamily (candidate d) := by
      intro n
      by_contra he
      exact hn ⟨n, fun x hx hp => he ⟨x,hp,hx⟩⟩
    rcases cases_of_failure h with h' | ⟨A,hA,h'⟩
    · exact hu h'
    · exact hs A hA h'

end FixedRank.Grouping
