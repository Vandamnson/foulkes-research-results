import FixedRank.Horizontal
import Mathlib.Algebra.Order.Group.Abs

/-! Uniform control of additive functionals by their values on products
of complete symmetric functions, after clearing the denominator. -/
namespace FixedRank.Errors
noncomputable section
variable {d : ℕ}

def strips (d : ℕ) : List ℕ → (Exponent d → ℤ)
  | [] => numerator (0 : Shape d)
  | j :: L => timesH j (strips d L)

def Controlled (n : ℕ) (F : Exponent d → ℤ) : Prop :=
  ∃ C : ℕ, ∀ (B : (Exponent d → ℤ) →+ ℤ) (U : ℤ), 0 ≤ U →
    (∀ L : List ℕ, L.sum = n → |B (strips d L)| ≤ U) → |B F| ≤ (C : ℤ) * U

theorem controlled_zero (d : ℕ) : Controlled 0 (numerator (0 : Shape d)) := by
  refine ⟨1, ?_⟩
  intro B U _ h
  rw [Nat.cast_one, one_mul]
  exact h [] rfl

theorem controlled_strip (n j : ℕ) (F : Exponent d → ℤ) :
    Controlled n F → Controlled (n+j) (timesH j F) := by
  rintro ⟨C, hC⟩
  refine ⟨C, ?_⟩
  intro B U hU h
  let A : (Exponent d → ℤ) →+ (Exponent d → ℤ) := {
    toFun := timesH j
    map_zero' := by funext p; simp [timesH]
    map_add' := by
      intro f g
      funext p
      simp [timesH, Finset.sum_add_distrib] }
  refine hC (B.comp A) U hU ?_
  intro L hL
  exact h (j :: L) (by rw [List.sum_cons, hL, Nat.add_comm])

theorem controlled_add (n : ℕ) (F G : Exponent d → ℤ) :
    Controlled n F → Controlled n G → Controlled n (F+G) := by
  rintro ⟨C, hC⟩ ⟨D, hD⟩
  refine ⟨C+D, ?_⟩
  intro B U hU h
  rw [map_add, Nat.cast_add, add_mul]
  exact (abs_add_le _ _).trans (add_le_add (hC B U hU h) (hD B U hU h))

theorem controlled_sub (n : ℕ) (F G : Exponent d → ℤ) :
    Controlled n F → Controlled n G → Controlled n (F-G) := by
  rintro ⟨C, hC⟩ ⟨D, hD⟩
  refine ⟨C+D, ?_⟩
  intro B U hU h
  rw [map_sub, Nat.cast_add, add_mul]
  exact (abs_sub _ _).trans (add_le_add (hC B U hU h) (hD B U hU h))

theorem controlled_sum (n : ℕ) (S : Finset (Shape d)) :
    (∀ l ∈ S, Controlled n (numerator l)) →
      Controlled n (fun p => ∑ l ∈ S, numerator l p) := by
  classical
  induction S using Finset.induction_on with
  | empty =>
    intro _
    have hz : (fun p => ∑ l ∈ (∅ : Finset (Shape d)), numerator l p) = 0 := by
      funext p
      simp
    rw [hz]
    refine ⟨0, ?_⟩
    intro B U _ _
    simp
  | insert l S hl ih =>
    intro h
    simp only [Finset.sum_insert hl]
    exact controlled_add n (numerator l) (fun p => ∑ m ∈ S, numerator m p)
      (h l (Finset.mem_insert_self _ _))
      (ih fun m hm => h m (Finset.mem_insert_of_mem hm))

end
end FixedRank.Errors
