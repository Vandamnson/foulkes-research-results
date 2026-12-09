import Concentration.Character
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Fin

/-! Enumerate a finite alphabet with a prescribed last letter.
Filtering a character sum commutes with this relabeling. -/
namespace FixedRank.Concentration
open Finset
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def rest (o : ι) : ℕ := Fintype.card {i : ι // i ≠ o}

theorem rest_succ (o : ι) : rest o + 1 = Fintype.card ι := by
  have hp : 0 < Fintype.card ι := Fintype.card_pos_iff.mpr ⟨o⟩
  unfold rest
  rw [Fintype.card_subtype_compl (fun i : ι => i = o), Fintype.card_subtype_eq]
  omega

noncomputable def enumeration (o : ι) : Fin (rest o + 1) ≃ ι :=
  let e := (finCongr (rest_succ o)).trans (Fintype.equivFin ι).symm
  e.trans (Equiv.swap (e (Fin.last (rest o))) o)

theorem enum_last (o : ι) : enumeration o (Fin.last (rest o)) = o :=
  Equiv.swap_apply_left _ _

theorem filtered_equiv {κ : Type*} [Fintype κ] [DecidableEq κ] (e : κ ≃ ι)
    (w : ι → ℝ) {a : ℕ} (P : Sym ι a → Prop) [DecidablePred P] :
    (∑ s : Sym κ a with P (Sym.equivCongr e s), mass (w ∘ e) s.val) =
      ∑ s : Sym ι a with P s, mass w s.val := by
  simp only [sum_filter]
  apply Fintype.sum_equiv (Sym.equivCongr e)
  intro s
  by_cases hs : P (Sym.equivCongr e s)
  · simp only [ite_eq_left hs]
    change (s.val.map (w ∘ e)).prod = ((s.val.map e).map w).prod
    rw [Multiset.map_map]
  · simp only [ite_eq_right hs]

theorem filtered_enumeration (o : ι) (w : ι → ℝ) {a : ℕ} (P : Sym ι a → Prop)
    [DecidablePred P] :
    (∑ s : Sym (Fin (rest o + 1)) a with P (Sym.equivCongr (enumeration o) s),
        mass (w ∘ enumeration o) s.val) =
      ∑ s : Sym ι a with P s, mass w s.val :=
  filtered_equiv (enumeration o) w P

end FixedRank.Concentration
