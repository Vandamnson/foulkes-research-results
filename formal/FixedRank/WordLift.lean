import FixedRank.Pack
import Mathlib.Data.Fintype.BigOperators

/-! Raise the outer degree by inserting one pure row at a prescribed
position. The case j ≠ 0 includes all strict raising operators. -/
namespace FixedRank.Radial.Words
open Finset

variable {a b d : ℕ}

def delete (q : Fin (a + 1)) (w : Word (Fin (a + 1) × Fin b) d) : Word (Fin a × Fin b) d :=
  fun z => w (q.succAbove z.1, z.2)

def pureAt (q : Fin (a + 1)) (w : Word (Fin (a + 1) × Fin b) d) : Prop :=
  ∀ t : Fin b, w (q, t) = 0

instance decidablePredPureAt (q : Fin (a + 1)) :
    DecidablePred (pureAt (b := b) (d := d) q) :=
  fun w => inferInstanceAs (Decidable (∀ t : Fin b, w (q, t) = 0))

noncomputable def lift (q : Fin (a + 1)) (f : Space (Fin a × Fin b) d) : Space (Fin (a + 1) × Fin b) d :=
  fun w => if pureAt q w then f (delete q w) else 0

theorem delete_apply (q : Fin (a + 1)) (w : Word (Fin (a + 1) × Fin b) d)
    (r : Fin a) (t : Fin b) :
    delete q w (r, t) = w (q.succAbove r, t) := rfl

theorem lift_apply (q : Fin (a + 1)) (f : Space (Fin a × Fin b) d)
    (w : Word (Fin (a + 1) × Fin b) d) :
    lift q f w = if pureAt q w then f (delete q w) else 0 := rfl

theorem pureAt_update_succAbove (q : Fin (a + 1)) (w : Word (Fin (a + 1) × Fin b) d)
    (r : Fin a) (t : Fin b) (j : Ix d) :
    pureAt q (Function.update w (q.succAbove r, t) j) ↔ pureAt q w := by
  unfold pureAt
  refine forall_congr' fun t' => ?_
  have h : (q, t') ≠ (q.succAbove r, t) := by
    intro hh
    exact Fin.succAbove_ne q r (congrArg Prod.fst hh).symm
  rw [Function.update_of_ne h]

theorem not_pureAt_update_row (q : Fin (a + 1)) (w : Word (Fin (a + 1) × Fin b) d)
    (t : Fin b) {j : Ix d} (hj : j ≠ 0) :
    ¬ pureAt q (Function.update w (q, t) j) := by
  intro h
  have h0 := h t
  rw [Function.update_self] at h0
  exact hj h0

theorem delete_update_succAbove (q : Fin (a + 1)) (w : Word (Fin (a + 1) × Fin b) d)
    (r : Fin a) (t : Fin b) (j : Ix d) :
    delete q (Function.update w (q.succAbove r, t) j)
      = Function.update (delete q w) (r, t) j := by
  funext z
  rcases z with ⟨r', t'⟩
  by_cases h : (r', t') = (r, t)
  · rw [h, Function.update_self, delete_apply, Function.update_self]
  · have h' : (q.succAbove r', t') ≠ (q.succAbove r, t) := by
      intro hh
      apply h
      rw [Prod.mk.injEq] at hh ⊢
      exact ⟨Fin.succAbove_right_injective hh.1, hh.2⟩
    rw [Function.update_of_ne h, delete_apply, delete_apply, Function.update_of_ne h']

theorem E_lift (q : Fin (a + 1)) (i : Ix d) {j : Ix d} (hj : j ≠ 0)
    (f : Space (Fin a × Fin b) d) :
    E (α := Fin (a + 1) × Fin b) i j (lift q f)
      = lift q (E (α := Fin a × Fin b) i j f) := by
  funext w
  have hrow :
      (∑ t : Fin b, if w (q, t) = i then lift q f (Function.update w (q, t) j) else 0) = 0 := by
    refine Finset.sum_eq_zero fun t _ => ?_
    rw [lift_apply, ite_eq_right (not_pureAt_update_row q w t hj), ite_self]
  rw [E_apply, Fintype.sum_prod_type, Fin.sum_univ_succAbove _ q, hrow, zero_add]
  by_cases hw : pureAt q w
  · rw [lift_apply q (E i j f) w, ite_eq_left hw, E_apply, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun r _ => Finset.sum_congr rfl fun t _ => ?_
    rw [lift_apply, ite_eq_left ((pureAt_update_succAbove q w r t j).2 hw),
      delete_update_succAbove, delete_apply]
  · rw [lift_apply q (E i j f) w, ite_eq_right hw]
    refine Finset.sum_eq_zero fun r _ => Finset.sum_eq_zero fun t _ => ?_
    rw [lift_apply, ite_eq_right (fun h => hw ((pureAt_update_succAbove q w r t j).1 h)), ite_self]

end FixedRank.Radial.Words

