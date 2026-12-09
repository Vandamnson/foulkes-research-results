import BinaryBridge.Path
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.List
import Mathlib.Data.Finsupp.Multiset
import Mathlib.Data.Sym.NatCard
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.List.OfFn

/-! The bound by the total mass on a word of nonnegative entries is
automatic. Its coordinates give a weak composition, or equivalently a
multiset on the positions. -/
namespace FixedRank.BinarySource
open BinaryBridge

def listWord (a s : ℕ) (f : {g : Fin a → ℕ // ∑ i, g i = s}) : Word s a s := by
  have he : (List.ofFn f.val).sum = s := by rw [List.sum_ofFn,f.property]
  exact ⟨List.ofFn f.val,List.length_ofFn,fun _ hx => (List.le_sum_of_mem hx).trans_eq he,he⟩

theorem listWord_bijective (a s : ℕ) : Function.Bijective (listWord a s) := by
  constructor
  · intro f g he
    have hl : List.ofFn f.val = List.ofFn g.val := congrArg Subtype.val he
    exact Subtype.ext (List.ofFn_injective hl)
  · rintro ⟨l,hl,_,hs⟩
    subst a
    have he : ∑ i, l.get i = s := by rw [← List.sum_ofFn,List.ofFn_get,hs]
    exact ⟨⟨l.get,he⟩,Subtype.ext (List.ofFn_get l)⟩

theorem word_card_choose_sum (a s : ℕ) :
    Nat.card (Word s a s) = (s+a-1).choose s := by
  let e := (Sym.equivNatSumOfFintype (Fin a) s).trans
    (Equiv.ofBijective (listWord a s) (listWord_bijective a s))
  rw [← Nat.card_congr e,Sym.natCard_sym_eq_choose,Nat.card_fin,Nat.add_comm a s]

theorem word_card (a s : ℕ) (ha : 1 ≤ a) :
    Nat.card (Word s a s) = (s+a-1).choose (a-1) := by
  rw [word_card_choose_sum]
  exact Nat.choose_symm_of_eq_add (by omega)

theorem choose_bound (a s : ℕ) (ha : 1 ≤ a) :
    (s+a-1).choose (a-1) ≤ (s+a).choose a := by
  rw [← word_card a s ha,word_card_choose_sum,← Nat.choose_symm_add (a:=s) (b:=a)]
  exact Nat.choose_le_choose _ (Nat.sub_le _ _)

theorem word_card_le (a s : ℕ) : Nat.card (Word s a s) ≤ (s+a).choose a := by
  rw [word_card_choose_sum,← Nat.choose_symm_add (a:=s) (b:=a)]
  exact Nat.choose_le_choose _ (Nat.sub_le _ _)

end FixedRank.BinarySource
