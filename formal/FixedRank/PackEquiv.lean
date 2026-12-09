import FixedRank.Coefficients
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.List.OfFn
import Mathlib.Data.Multiset.Filter
import Mathlib.Logic.Equiv.Basic

/-! Enumerations of a multiset and uniqueness up to permutation.
We match the indices over each value, keeping all its repetitions. -/
namespace FixedRank
variable {α : Type*} {n : ℕ}

theorem multiset_enumerate (s : Multiset α) (h : s.card = n) :
    ∃ f : Fin n → α, Finset.univ.val.map f = s := by
  rw [← h,← Multiset.length_toList]
  exact ⟨s.toList.get, by rw [Fin.univ_val_map,List.ofFn_get,Multiset.coe_toList]⟩

theorem multiset_reindex (f g : Fin n → α)
    (h : Finset.univ.val.map f = Finset.univ.val.map g) :
    ∃ σ : Equiv.Perm (Fin n), ∀ i, f (σ i) = g i := by
  classical
  have hc (u : Fin n → α) (x : α) :
      Fintype.card {i // u i = x} = (Finset.univ.val.map u).count x := by
    rw [Fintype.card_subtype,Multiset.count_map]
    simp only [eq_comm (a := x), Finset.card, Finset.filter_val]
  let e (x : α) : {i // g i = x} ≃ {i // f i = x} :=
    Fintype.equivOfCardEq (by rw [hc,hc,h])
  exact ⟨Equiv.ofFiberEquiv e,Equiv.ofFiberEquiv_map e⟩

end FixedRank
