import Mathlib.Combinatorics.Enumerative.Composition
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Algebra.BigOperators.Fin

/-! Expand inverse coefficients as a signed sum of ordered products,
using Mathlib's finite compositions, including the empty composition. -/
namespace FixedRank.Series
open Finset
variable {n : ℕ}

def addBlock (n : ℕ) (x : Σ i : Fin (n+1), Composition i.val) : Composition (n+1) where
  blocks := (n+1-x.1.val) :: x.2.blocks
  blocks_pos := by
    intro i hi
    rcases List.mem_cons.mp hi with rfl | h
    · omega
    · exact x.2.blocks_pos h
  blocks_sum := by simp only [List.sum_cons,Composition.blocks_sum]; omega

theorem addBlock_bijective (n : ℕ) : Function.Bijective (addBlock n) := by
  constructor
  · rintro ⟨i,c⟩ ⟨j,e⟩ h
    have he := congrArg Composition.blocks h
    simp only [addBlock,List.cons.injEq] at he
    have hij : i = j := Fin.ext (by omega)
    subst j
    exact congrArg (fun z : Composition i.val => (⟨i,z⟩ : Σ j : Fin (n+1), Composition j.val)) (Composition.ext he.2)
  · rintro ⟨xs,hpos,hs⟩
    cases xs with
    | nil => simp at hs
    | cons k ks =>
      have hk := hpos (by simp : k ∈ k :: ks)
      rw [List.sum_cons] at hs
      let i : Fin (n+1) := ⟨ks.sum,by omega⟩
      let c : Composition i.val := ⟨ks,fun h => hpos (List.mem_cons_of_mem _ h),rfl⟩
      refine ⟨⟨i,c⟩,Composition.ext ?_⟩
      change (n+1-ks.sum) :: ks = k :: ks
      rw [show n+1-ks.sum = k by omega]

variable {R : Type*} [CommRing R]

def reciprocalTerm (f : ℕ → R) (c : Composition n) : R :=
  (c.blocks.map fun i => - f i).prod

theorem reciprocal_formula (f g : ℕ → R) (hg : g 0 = 1)
    (hr : ∀ m, g (m+1) = ∑ i : Fin (m+1), - f (m+1-i.val) * g i.val) (n : ℕ) :
    g n = ∑ c : Composition n, reciprocalTerm f c := by
  induction n using Nat.strong_induction_on with
  | h n ih =>
    cases n with
    | zero =>
      let e : Composition 0 := ⟨[],by simp,rfl⟩
      rw [hg,sum_eq_single_of_mem e (mem_univ e)]
      · rfl
      · intro x _ hx
        exact (hx (Composition.ext (x.blocks_eq_nil.mpr rfl))).elim
    | succ m =>
      let e := Equiv.ofBijective (addBlock m) (addBlock_bijective m)
      rw [hr,← Equiv.sum_comp e (reciprocalTerm f),Fintype.sum_sigma]
      apply sum_congr rfl
      intro i _
      rw [ih i.val i.isLt,mul_sum]
      exact sum_congr rfl fun c _ => by simp only [e,Equiv.ofBijective_apply,
        reciprocalTerm,addBlock,List.map_cons,List.prod_cons]

theorem reciprocal_budget (n : ℕ) :
    Fintype.card (Composition n) ≤ 2^n ∧ ∀ c : Composition n, c.length ≤ n := by
  rw [composition_card]
  exact ⟨Nat.pow_le_pow_right (by decide) (Nat.sub_le _ _),fun c => c.length_le⟩

end FixedRank.Series
