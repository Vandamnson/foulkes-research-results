import Conditioned.Cells
import Cycles.Oscillation
import Cycles.Size

/-! The bounded alphabet of plethysm letters is equinumerous with the
multisets of degree `g` over `d+2` letters. Consequently the unit-weight
character sum is the multiset volume of the letter alphabet. -/

namespace FixedRank.Growth
open Extraction Cycles Concentration Conditioned Saddle
noncomputable section

theorem multiset_card_finsetSum {ι α : Type*} (s : Finset ι) (f : ι → Multiset α) :
    Multiset.card (∑ i ∈ s, f i) = ∑ i ∈ s, Multiset.card (f i) := by
  classical
  refine Finset.induction_on s ?_ ?_
  · simp
  · intro b t hb ih
    rw [Finset.sum_insert hb, Finset.sum_insert hb, Multiset.card_add, ih]

theorem multiset_count_finsetSum {ι α : Type*} [DecidableEq α] (a : α) (s : Finset ι)
    (f : ι → Multiset α) :
    Multiset.count a (∑ i ∈ s, f i) = ∑ i ∈ s, Multiset.count a (f i) := by
  classical
  refine Finset.induction_on s ?_ ?_
  · simp
  · intro b t hb ih
    rw [Finset.sum_insert hb, Finset.sum_insert hb, Multiset.count_add, ih]

section CellSym
variable {n g : ℕ}

/-- The multiset of letters recorded by a cell: letter `i` repeated
according to its exponent. -/
def cellMultiset (k : Cell n g) : Multiset (Fin n) :=
  ∑ i, Multiset.replicate (k.val i).val i

theorem count_cellMultiset (k : Cell n g) (j : Fin n) :
    Multiset.count j (cellMultiset k) = (k.val j).val := by
  unfold cellMultiset
  rw [multiset_count_finsetSum]
  simp [Multiset.count_replicate]

theorem card_cellMultiset (k : Cell n g) :
    Multiset.card (cellMultiset k) = g := by
  unfold cellMultiset
  rw [multiset_card_finsetSum]
  simp only [Multiset.card_replicate]
  exact k.property

theorem sum_count_sym (s : Sym (Fin n) g) :
    ∑ i, Multiset.count i s.1 = g := by
  calc ∑ i, Multiset.count i s.1
        = ∑ i ∈ s.1.toFinset, Multiset.count i s.1 :=
          (Finset.sum_subset (Finset.subset_univ _) fun x _ hx =>
            Multiset.count_eq_zero.mpr fun h => hx (Multiset.mem_toFinset.mpr h)).symm
    _ = Multiset.card s.1 := Multiset.toFinset_sum_count_eq s.1
    _ = g := s.2

def cellToSym (k : Cell n g) : Sym (Fin n) g :=
  Sym.mk (cellMultiset k) (card_cellMultiset k)

def symToCell (s : Sym (Fin n) g) : Cell n g :=
  ⟨fun i => ⟨Multiset.count i s.1,
      Nat.lt_succ_of_le ((Multiset.count_le_card _ _).trans_eq s.2)⟩,
    sum_count_sym s⟩

end CellSym

/-- Cells of total exponent `g` on `n` letters are exactly the degree-`g`
multisets on `n` letters. -/
def cellSymEquiv (n g : ℕ) : Cell n g ≃ Sym (Fin n) g where
  toFun := cellToSym
  invFun := symToCell
  left_inv k := by
    apply Subtype.ext
    funext i
    apply Fin.ext
    exact count_cellMultiset k i
  right_inv s := by
    apply Sym.coe_injective
    ext a
    exact count_cellMultiset (symToCell s) a

theorem card_cell_sym (n g : ℕ) :
    Fintype.card (Cell n g) = Fintype.card (Sym (Fin n) g) :=
  Fintype.card_congr (cellSymEquiv n g)

theorem letters_volume (d g : ℕ) :
    (Fintype.card (Letters d g) : ℝ) = volume (Fin (d+2)) g := by
  unfold volume
  rw [Fintype.card_congr (cellEquiv d g), card_cell_sym]

theorem H_volume (d a g : ℕ) :
    H a g (fun _ : Fin (d+2) => 1) = volume (Letters d g) a :=
  Complex.ofReal_injective
    ((H_one_eq_cChar (d := d) a g).trans (cChar_unit (Letters d g) a))

end
end FixedRank.Growth

