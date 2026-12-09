import FixedRank.Alternant
import Mathlib.Order.Preorder.Finite

/-! Schur extraction in the bialternant convention, with exponents shifted
by the same constant in every variable. The denominator is the alternant
of (0,-1,...,-d). A Schur expansion is specified by a finite identity
after clearing that denominator. We prove uniqueness and identify any such
coefficients with the counts in FixedRank.Coefficients. -/

namespace FixedRank
noncomputable section
open Finset
variable {d a b : ℕ}

abbrev Exponent (d : ℕ) := Fin (d+1) → ℤ

def shifted (l : Shape d) : Exponent d := fun i => (l i : ℤ) - i.val

theorem shifted_strict {l : Shape d} (hl : Antitone l) : StrictAnti (shifted l) := by
  intro i j hij
  have h := hl hij.le
  have hv : i.val < j.val := hij
  unfold shifted
  omega

theorem shifted_orbit {l m : Shape d} (hl : Antitone l) (hm : Antitone m)
    (σ : Equiv.Perm (Fin (d+1))) :
    shifted l = shifted m ∘ σ ↔ l = m ∧ σ = 1 := by
  constructor
  · intro h
    have hmono : StrictMono σ := by
      intro i j hij
      have hlt := shifted_strict hl hij
      rw [h] at hlt
      exact (shifted_strict hm).lt_iff_gt.mp hlt
    have hs : σ = 1 := Equiv.ext fun _ => hmono.apply_eq
    subst σ
    refine ⟨funext fun i => ?_, rfl⟩
    have hi : (l i : ℤ) - i.val = (m i : ℤ) - i.val := congrFun h i
    omega
  · rintro ⟨rfl,rfl⟩
    rfl

/-- Coefficient of X^p in the numerator alternant of a single shape. -/
def numerator (m : Shape d) (p : Exponent d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)),
    if p = shifted m ∘ σ then (Equiv.Perm.sign σ : ℤ) else 0

theorem numerator_dominant {l m : Shape d} (hl : Antitone l) (hm : Antitone m) :
    numerator m (shifted l) = if l = m then 1 else 0 := by
  classical
  unfold numerator
  simp_rw [shifted_orbit hl hm]
  by_cases he : l = m <;> simp [he]

/-- Weight multiplicity in h_a[h_b], as a multiset of full monomials. -/
def weightCount (a b : ℕ) (p : Exponent d) : ℕ :=
  Nat.card {s : Multiset (Shape d) // s.card = a ∧ (∀ v ∈ s, mass v = b) ∧
    ∀ i, (s.sum i : ℤ) = p i}

/-- Multiply the character by the denominator. -/
def cleared (a b : ℕ) (p : Exponent d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)), (Equiv.Perm.sign σ : ℤ) *
    (weightCount a b (fun i => p i + (σ i).val) : ℤ)

theorem cleared_dominant (l : Shape d) : cleared a b (shifted l) = alternant a b l := by
  unfold cleared alternant
  refine sum_congr rfl fun σ _ => ?_
  have he : weightCount a b (fun i => shifted l i + (σ i).val) =
      Nat.card (Full a b l σ) := by
    unfold weightCount Full shifted
    congr 2
    funext s
    apply propext
    refine and_congr_right fun _ => and_congr_right fun _ => ?_
    exact forall_congr' fun i => by dsimp only; omega
  rw [he]

def SchurExpansion (a b : ℕ) (S : Finset (Shape d)) (c : Shape d → ℤ) : Prop :=
  (∀ m ∈ S, IsShape a b m) ∧ (∀ m ∉ S, c m = 0) ∧
    ∀ p : Exponent d, cleared a b p = ∑ m ∈ S, c m * numerator m p

theorem schur_extraction {S : Finset (Shape d)} {c : Shape d → ℤ}
    (hex : SchurExpansion a b S c) {l : Shape d} (hl : IsShape a b l) :
    coeff a b l = c l := by
  classical
  rw [coeff_eq_alternant hl, ← cleared_dominant, hex.2.2, sum_eq_single l]
  · simp [numerator_dominant hl.1 hl.1]
  · intro m hm hne
    simp [numerator_dominant hl.1 (hex.1 m hm).1, Ne.symm hne]
  · intro hn
    rw [hex.2.1 l hn, zero_mul]

theorem schur_unique {S T : Finset (Shape d)} {c e : Shape d → ℤ}
    (h : SchurExpansion a b S c) (g : SchurExpansion a b T e) : c = e := by
  funext l
  by_cases hl : IsShape a b l
  · exact (schur_extraction h hl).symm.trans (schur_extraction g hl)
  · rw [h.2.1 l (fun hmem => hl (h.1 l hmem)), g.2.1 l (fun hmem => hl (g.1 l hmem))]

end
end FixedRank
