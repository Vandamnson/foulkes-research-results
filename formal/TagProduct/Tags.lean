import FixedRank.Coefficients
import Mathlib.Data.Multiset.Filter
import Mathlib.Data.Multiset.Replicate
import Mathlib.Data.Sym.Card
import Mathlib.Tactic.FinCases

/-! Separate the factors involving the third variable from the binary
ones. Once the first group is known, the number of padding zeros in
the record of binary exponents is known as well. -/
namespace FixedRank.TagProduct
open Multiset
variable {b m : ℕ} {s t : Multiset (Shape 2)}

def tag (s : Multiset (Shape 2)) := s.filter (fun v => v 2 ≠ 0)

def binaryPart (s : Multiset (Shape 2)) := s.filter (fun v => ¬v 2 ≠ 0)

theorem split_tag (s : Multiset (Shape 2)) : tag s + binaryPart s = s :=
  filter_add_not _ _

theorem tag_add (s t : Multiset (Shape 2)) : tag (s+t) = tag s + tag t :=
  filter_add _ _ _

theorem tag_zero_of_sum (h : s.sum 2 = 0) : tag s = 0 := by
  induction s using Multiset.induction_on with
  | empty => simp [tag]
  | @cons v s ih =>
    rw [sum_cons,Pi.add_apply] at h
    have hv : v 2 = 0 := by omega
    have hs := ih (by omega)
    unfold tag at *
    rw [filter_cons_of_neg _ (by simpa only [not_not] using hv),hs]

def second (b : ℕ) (v : Shape 2) : Fin (b+1) :=
  ⟨min (v 1) b,Nat.lt_succ_of_le (min_le_right _ _)⟩

def restore (x : Fin (b+1)) : Shape 2 :=
  fun i => if i = 0 then b-x.val else if i = 1 then x.val else 0

theorem restore_second {v : Shape 2} (hb : (∑ i, v i) = b) (hv : v 2 = 0) :
    restore (second b v) = v := by
  rw [Fin.sum_univ_three] at hb
  have h : min (v 1) b = v 1 := min_eq_left (by omega)
  funext i
  fin_cases i <;> simp [restore,second,h,hv]
  omega

theorem restore_binary (hbs : ∀ v ∈ s, (∑ i, v i) = b) :
    ((binaryPart s).map (second b)).map restore = binaryPart s := by
  rw [Multiset.map_map]
  refine (Multiset.map_congr rfl ?_).trans (Multiset.map_id' _)
  intro v hv
  obtain ⟨hm,hv⟩ := mem_filter.mp hv
  exact restore_second (hbs v hm) (not_not.mp hv)

def code (b m : ℕ) (s : Multiset (Shape 2)) : Sym (Fin (b+1)) m :=
  if h : (binaryPart s).card ≤ m then
    Sym.mk ((binaryPart s).map (second b) + replicate (m-(binaryPart s).card) 0)
      (by rw [card_add,card_map,card_replicate,Nat.add_sub_of_le h])
  else Sym.mk (replicate m 0) (card_replicate _ _)

theorem code_eq (b : ℕ) (hs : s.card = m) :
    (code b m s).val = (binaryPart s).map (second b) + replicate (tag s).card 0 := by
  have he := congrArg Multiset.card (split_tag s)
  rw [card_add,hs] at he
  unfold code
  split
  · change (binaryPart s).map (second b) + replicate (m - (binaryPart s).card) 0 = _
    rw [show m - (binaryPart s).card = (tag s).card by omega]
  · omega

theorem tag_code_injective (hs : s.card = m) (ht : t.card = m)
    (hbs : ∀ v ∈ s, (∑ i, v i) = b) (hbt : ∀ v ∈ t, (∑ i, v i) = b)
    (htag : tag s = tag t) (hcode : code b m s = code b m t) : s = t := by
  have he := congrArg (fun z : Sym (Fin (b+1)) m => z.val) hcode
  change (code b m s).val = (code b m t).val at he
  rw [code_eq b hs,code_eq b ht,htag] at he
  have hp := congrArg (Multiset.map restore) (add_right_cancel he)
  rw [restore_binary hbs,restore_binary hbt] at hp
  exact (split_tag s).symm.trans ((congrArg₂ (· + ·) htag hp).trans (split_tag t))

theorem code_card (b m : ℕ) :
    Nat.card (Sym (Fin (b+1)) m) = (b+m).choose b := by
  rw [Nat.card_eq_fintype_card,Sym.card_sym_eq_choose,Fintype.card_fin,
    show b+1+m-1 = b+m by omega]
  exact Nat.choose_symm_of_eq_add (Nat.add_comm b m)

end FixedRank.TagProduct
