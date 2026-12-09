import LargeGap.Comparison
import Pieces.Complete

/-! The threshold on the last row can be measured in units of a²,
uniformly over the larger degree. At large degree ratios the third
row alone suffices. -/
namespace FixedRank.Universal
open Sample

theorem long_range (d : ℕ) :
    ∃ M : ℕ, 1 ≤ M ∧ ∀ K : ℕ, 0 < K → ∃ N : ℕ, ∀ a b : ℕ,
      N ≤ a → M*a ≤ b → ∀ l : Shape (d+2), IsShape a b l →
        a^2 ≤ K*l 2 → Compare a b l := by
  obtain ⟨M,hM,h⟩ := long_strict d
  refine ⟨M,hM,?_⟩
  intro K hK
  obtain ⟨N,hN⟩ := h K hK
  refine ⟨N+1,?_⟩
  intro a b ha hb l hl h3
  by_cases hquad : a*(a-1) ≤ b
  · have hab : a ≤ b := (Nat.le_mul_of_pos_left a hM).trans hb
    exact Radial.Words.quadratic_compare hl (by omega) (by omega) hquad
  have hb2 : b ≤ a^2 := by
    rw [pow_two]
    exact (lt_of_not_ge hquad).le.trans (Nat.mul_le_mul_left a (Nat.sub_le _ _))
  exact (hN a b (by omega) hb hb2 l hl h3).le

theorem square_last (d K : ℕ) (hK : 0 < K) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → ∀ l : Shape (d+2), IsShape a b l →
      a^2 ≤ K*l (Fin.last (d+2)) → Compare a b l := by
  obtain ⟨M,hM,h⟩ := long_range d
  obtain ⟨N,hN⟩ := h K hK
  obtain ⟨T,hT⟩ := Pieces.interior_all_ratios (d+1) (by omega) (M*K) (Nat.mul_pos hM hK)
  refine ⟨N+T,?_⟩
  intro a b ha hab l hl hlast
  rcases le_total (M*a) b with hb | hb
  · exact hN a b (by omega) hb l hl
      (hlast.trans (Nat.mul_le_mul_left _ (hl.1 (Fin.le_last _))))
  refine hT a b (by omega) hab l hl fun i => ?_
  calc
    a*b ≤ a*(M*a) := Nat.mul_le_mul_left _ hb
    _ = M*a^2 := by ring
    _ ≤ M*(K*l i) := Nat.mul_le_mul_left M
      (hlast.trans (Nat.mul_le_mul_left _ (hl.1 (Fin.le_last i))))
    _ = _ := (Nat.mul_assoc M K _).symm

theorem schur_square_last (d K : ℕ) (hK : 0 < K) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
      ∀ (S T : Finset (Shape (d+2))) (c e : Shape (d+2) → ℤ),
        SchurExpansion a b S c → SchurExpansion b a T e →
        ∀ l : Shape (d+2), IsShape a b l → a^2 ≤ K*l (Fin.last (d+2)) → c l ≤ e l := by
  obtain ⟨N,hN⟩ := square_last d K hK
  refine ⟨N,?_⟩
  intro a b ha hab S T c e hc he l hl hlast
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hc hl, ← schur_extraction he hl']
  exact hN a b ha hab l hl hlast

def square_edge (d M : ℕ) : Prop :=
  ∀ n : ℕ, ∃ x : Sample d, n ≤ x.a ∧ Failing Unresolved x ∧
    0 < x.l (Fin.last (d+2)) ∧ n*x.l (Fin.last (d+2)) < x.a^2 ∧
    (x.b < M*x.a ∨ n*x.s < x.a^2)

theorem schur_iff_no_square_edge :
    (∀ rank : ℕ, 0 < rank → SchurAsymptotic rank) ↔ ∀ d M : ℕ, ¬square_edge d M := by
  constructor
  · intro hall d M he
    obtain ⟨N,hN⟩ := (schur_iff_compressed (d+3)).mp (hall (d+3) (by omega))
    obtain ⟨x,ha,hx,_⟩ := he N
    have had : x.Admissible := hx.1.1.1.1.1
    exact hx.2 ((compare_iff_increment had.2.1.le x.l).mp
      (hN x.a x.b ha had.2.1.le x.l had.2.2.1))
  · intro h
    apply Pieces.schur_iff_no_frontier_edge.mpr
    intro d he
    obtain ⟨M,_,hM⟩ := long_range d
    apply h d M
    intro n
    obtain ⟨T,hT⟩ := square_last d (n+1) (by omega)
    obtain ⟨N,hN⟩ := hM (n+1) (by omega)
    obtain ⟨x,ha,hx,hp,_⟩ := he (N+T+n)
    have had : x.Admissible := hx.1.1.1.1.1
    have hn : ¬Compare x.a x.b x.l :=
      fun hc => hx.2 ((compare_iff_increment had.2.1.le x.l).mp hc)
    refine ⟨x,by omega,hx,hp,?_,?_⟩
    · by_contra! hlarge
      exact hn (hT x.a x.b (by omega) had.2.1.le x.l had.2.2.1
        (hlarge.trans (Nat.mul_le_mul_right _ (Nat.le_succ n))))
    · by_cases hb : x.b < M*x.a
      · exact Or.inl hb
      right
      by_contra! hlarge
      exact hn (hN x.a x.b (by omega) (le_of_not_gt hb) x.l had.2.2.1
        (hlarge.trans (Nat.mul_le_mul_right _ (Nat.le_succ n))))

end FixedRank.Universal
