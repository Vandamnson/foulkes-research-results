import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.Data.Finset.Sort
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring

/-! A determinant cut down to permutations preserving equal radii.
Within each radius class we use the inherited order on the coordinates. -/
namespace FixedRank.Blocks
open Finset
noncomputable section
variable {n : ℕ}

def subgroup (x : Fin n → ℝ) : Finset (Equiv.Perm (Fin n)) :=
  univ.filter fun π => ∀ i, x (π i) = x i

theorem mem_subgroup {x : Fin n → ℝ} {π : Equiv.Perm (Fin n)} :
    π ∈ subgroup x ↔ ∀ i, x (π i) = x i := by
  simp only [subgroup, mem_filter, mem_univ, true_and]

theorem subgroup_nonempty (x : Fin n → ℝ) : (subgroup x).Nonempty :=
  ⟨1,mem_subgroup.mpr fun _ => rfl⟩

def size (x : Fin n → ℝ) (b : ℝ) := Fintype.card {i // x i = b}

def ordered (x : Fin n → ℝ) (b : ℝ) : Fin (size x b) ≃o {i // x i = b} :=
  Fintype.orderIsoFinOfCardEq _ rfl

def index (x : Fin n → ℝ) (b : ℝ) (i : Fin (size x b)) : Fin n :=
  (ordered x b i).val

theorem index_value (x : Fin n → ℝ) (b : ℝ) (i : Fin (size x b)) :
    x (index x b i) = b := (ordered x b i).property

theorem index_strict (x : Fin n → ℝ) (b : ℝ) : StrictMono (index x b) :=
  fun _ _ h => (ordered x b).strictMono h

theorem index_surj (x : Fin n → ℝ) (b : ℝ) (i : Fin n) (h : x i = b) :
    ∃ j, index x b j = i := by
  obtain ⟨j,hj⟩ := (ordered x b).surjective ⟨i,h⟩
  exact ⟨j,congrArg Subtype.val hj⟩

variable {R : Type*} [CommRing R]

def masked (x : Fin n → ℝ) (F : Fin n → Fin n → R) : Matrix (Fin n) (Fin n) R :=
  Matrix.of fun i j => if x i = x j then F i j else 0

theorem masked_sum (x : Fin n → ℝ) (F : Fin n → Fin n → R) :
    (masked x F).det = ∑ π ∈ subgroup x, ((Equiv.Perm.sign π : ℤ) : R) *
      ∏ i, F (π i) i := by
  rw [Matrix.det_apply']
  have h : (∑ π : Equiv.Perm (Fin n), ((Equiv.Perm.sign π : ℤ) : R) *
      ∏ i, masked x F (π i) i) =
      ∑ π ∈ subgroup x, ((Equiv.Perm.sign π : ℤ) : R) * ∏ i, masked x F (π i) i := by
    symm
    refine sum_subset (subset_univ _) ?_
    intro π _ hn
    obtain ⟨i,hi⟩ := not_forall.mp (mt mem_subgroup.mpr hn)
    rw [prod_eq_zero (f := fun j => masked x F (π j) j) (mem_univ i) (show masked x F (π i) i = 0 from ite_eq_right hi),mul_zero]
  rw [h]
  refine sum_congr rfl fun π hπ => congrArg _ (prod_congr rfl fun i _ => ?_)
  exact ite_eq_left (mem_subgroup.mp hπ i)

theorem masked_det (x : Fin n → ℝ) (F : Fin n → Fin n → R) :
    (masked x F).det = ∏ b ∈ univ.image x,
      (Matrix.of fun i j : Fin (size x b) => F (index x b i) (index x b j)).det := by
  have h : Matrix.BlockTriangular (masked x F) x := by
    intro i j hij
    exact ite_eq_right (ne_of_gt hij)
  rw [h.det]
  refine prod_congr rfl fun b _ => ?_
  rw [← Matrix.det_submatrix_equiv_self (ordered x b).toEquiv]
  apply congrArg Matrix.det
  ext i j
  change (if x (index x b i) = x (index x b j) then F (index x b i) (index x b j) else 0) = _
  rw [ite_eq_left ((index_value x b i).trans (index_value x b j).symm)]
  rfl

end
end FixedRank.Blocks

/-! Adjacent positions inside a radius class are adjacent in the original order
when the radii are monotone. Products can be grouped by radius in any order. -/
namespace FixedRank.Blocks
open Finset
noncomputable section
variable {n : ℕ}

theorem index_next {x : Fin n → ℝ} (hx : Antitone x) (b : ℝ)
    (i j : Fin (size x b)) (h : j.val = i.val + 1) :
    (index x b j).val = (index x b i).val + 1 := by
  have hij : i < j := by omega
  have ht := index_strict x b hij
  by_contra hn
  let k : Fin n := ⟨(index x b i).val + 1, by omega⟩
  have hi : index x b i < k := by simp [k, Fin.lt_def]
  have hj : k < index x b j := by
    change (index x b i).val + 1 < (index x b j).val
    omega
  have hk : x k = b := le_antisymm
    ((hx hi.le).trans_eq (index_value x b i))
    ((index_value x b j).symm.trans_le (hx hj.le))
  obtain ⟨w,hw⟩ := index_surj x b k hk
  rw [← hw] at hi hj
  have hiw := (index_strict x b).lt_iff_lt.mp hi
  have hwj := (index_strict x b).lt_iff_lt.mp hj
  omega

theorem index_offset {x : Fin n → ℝ} (hx : Antitone x) (b : ℝ) :
    ∃ c : ℕ, ∀ i : Fin (size x b), (index x b i).val = c + i.val := by
  by_cases hb : 0 < size x b
  · refine ⟨(index x b ⟨0,hb⟩).val, ?_⟩
    rintro ⟨i,hi⟩
    induction i with
    | zero => rfl
    | succ i ih =>
      have hi' : i < size x b := by omega
      have h := index_next hx b ⟨i,hi'⟩ ⟨i+1,hi⟩ rfl
      exact h.trans (congrArg (· + 1) (ih hi'))
  · exact ⟨0,fun i => by omega⟩

variable {M : Type*} [CommMonoid M]

theorem prod_index (x : Fin n → ℝ) (b : ℝ) (f : Fin n → M) :
    (∏ i, f (index x b i)) = ∏ i ∈ univ.filter (fun i => x i = b), f i := by
  refine prod_bij (fun i _ => index x b i) (fun i _ => mem_filter.mpr
    ⟨mem_univ _,index_value x b i⟩) (fun _ _ _ _ h => (index_strict x b).injective h) ?_
    (fun _ _ => rfl)
  intro i hi
  obtain ⟨j,hj⟩ := index_surj x b i (mem_filter.mp hi).2
  exact ⟨j,mem_univ _,hj⟩

theorem prod_classes (x : Fin n → ℝ) (f : Fin n → M) :
    (∏ b ∈ univ.image x, ∏ i, f (index x b i)) = ∏ i, f i := by
  simp_rw [prod_index]
  exact prod_fiberwise_of_maps_to (fun i hi => mem_image_of_mem x hi) f

theorem prod_pairs (x : Fin n → ℝ) (f : Fin n → Fin n → M) :
    (∏ b ∈ univ.image x, ∏ j, ∏ i ∈ univ.filter (· < j), f (index x b i) (index x b j)) =
      ∏ j, ∏ i ∈ univ.filter (fun i => i < j ∧ x i = x j), f i j := by
  rw [← prod_classes x (fun j => ∏ i ∈ univ.filter (fun i => i < j ∧ x i = x j), f i j)]
  refine prod_congr rfl fun b _ => prod_congr rfl fun j _ => ?_
  refine prod_bij (fun i _ => index x b i) ?_ (fun _ _ _ _ h => (index_strict x b).injective h)
    ?_ (fun _ _ => rfl)
  · intro i hi
    exact mem_filter.mpr ⟨mem_univ _,index_strict x b (mem_filter.mp hi).2,
      (index_value x b i).trans (index_value x b j).symm⟩
  · intro i hi
    obtain ⟨_,hlt,he⟩ := mem_filter.mp hi
    obtain ⟨k,rfl⟩ := index_surj x b i (he.trans (index_value x b j))
    exact ⟨k,mem_filter.mpr ⟨mem_univ _,(index_strict x b).lt_iff_lt.mp hlt⟩,rfl⟩

end
end FixedRank.Blocks
