import Series.Products
import Series.Expansion

/-! The general homogeneous character of a product of complete plethysms.
The integer weight count of `ProdLabel a b d` is symmetric under permuting
coordinates and homogeneous of degree `∑ t, a t * b t`. -/

namespace FixedRank.Series
open Radial.Words

noncomputable section

variable {d : ℕ}

/-- Permute the coordinates of a shape. -/
def prodChar_permShape (τ : Equiv.Perm (Fin (d+1))) (v : Shape d) : Shape d := v ∘ τ

theorem prodChar_perm_prop {m k : ℕ} {s : Multiset (Shape d)}
    (h : s.card = m ∧ ∀ v ∈ s, mass v = k) (τ : Equiv.Perm (Fin (d+1))) :
    (s.map (prodChar_permShape τ)).card = m ∧
      ∀ v ∈ s.map (prodChar_permShape τ), mass v = k := by
  refine ⟨(Multiset.card_map _ _).trans h.1, ?_⟩
  intro w hw
  obtain ⟨v, hv, rfl⟩ := Multiset.mem_map.mp hw
  exact (Equiv.sum_comp τ v).trans (h.2 v hv)

/-- Permute the coordinates of every shape in every factor of a product label. -/
def prodChar_permLabel {ι : Type} (a b : ι → ℕ) (τ : Equiv.Perm (Fin (d+1)))
    (y : ProdLabel a b d) : ProdLabel a b d :=
  fun t => ⟨(y t).val.map (prodChar_permShape τ), prodChar_perm_prop (y t).property τ⟩

theorem prodChar_sum_map_permShape (τ : Equiv.Perm (Fin (d+1))) (s : Multiset (Shape d)) :
    (s.map (prodChar_permShape τ)).sum = prodChar_permShape τ s.sum := by
  induction s using Multiset.induction_on with
  | empty => rfl
  | cons v s ih =>
    rw [Multiset.map_cons, Multiset.sum_cons, ih, Multiset.sum_cons]
    rfl

theorem prodChar_prodWt_perm {ι : Type} [Fintype ι] (a b : ι → ℕ)
    (τ : Equiv.Perm (Fin (d+1))) (y : ProdLabel a b d) :
    prodWt a b (prodChar_permLabel a b τ y) = prodChar_permShape τ (prodWt a b y) := by
  funext i
  simp only [prodWt,Finset.sum_apply,prodChar_permLabel,prodChar_sum_map_permShape]
  change (∑ t, (y t).val.sum (τ i)) = (∑ t, (y t).val.sum) (τ i)
  rw [Finset.sum_apply]

theorem prodChar_map_cancel (τ : Equiv.Perm (Fin (d+1))) (s : Multiset (Shape d)) :
    (s.map (prodChar_permShape τ)).map (prodChar_permShape τ.symm) = s := by
  simp [prodChar_permShape, Multiset.map_map, Function.comp_def]

/-- Permuting coordinates identifies labels of weight `p` with labels of
weight `p ∘ τ`. -/
def prodChar_fiberEquiv {ι : Type} [Fintype ι] (a b : ι → ℕ) (p : Exponent d)
    (τ : Equiv.Perm (Fin (d+1))) :
    {y : ProdLabel a b d // ∀ i, (prodWt a b y i : ℤ) = p i} ≃
      {y : ProdLabel a b d // ∀ i, (prodWt a b y i : ℤ) = (p ∘ τ) i} where
  toFun x := ⟨prodChar_permLabel a b τ x.val, fun i => by
    rw [prodChar_prodWt_perm]
    exact x.property (τ i)⟩
  invFun x := ⟨prodChar_permLabel a b τ.symm x.val, fun i => by
    rw [prodChar_prodWt_perm]
    exact (x.property (τ.symm i)).trans (congrArg p (τ.apply_symm_apply i))⟩
  left_inv x := by
    apply Subtype.ext
    funext t
    apply Subtype.ext
    exact prodChar_map_cancel τ (x.val t).val
  right_inv x := by
    apply Subtype.ext
    funext t
    apply Subtype.ext
    exact prodChar_map_cancel τ.symm (x.val t).val

theorem prodChar_coord_sum {ι : Type} [Fintype ι] (a b : ι → ℕ) (y : ProdLabel a b d) :
    ∑ i : Fin (d+1), prodWt a b y i = ∑ t, a t * b t := by
  simp only [prodWt,Finset.sum_apply]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun t _ =>
    (total_mass (y t).property.2).trans (congrArg (· * b t) (y t).property.1)

theorem prodChar_symmetric {ι : Type} [Fintype ι] (a b : ι → ℕ) :
    Symmetric (fun p : Exponent d =>
      (Nat.card {y : ProdLabel a b d // ∀ i, (prodWt a b y i : ℤ) = p i} : ℤ)) := by
  intro p τ
  exact congrArg (Nat.cast : ℕ → ℤ) (Nat.card_congr (prodChar_fiberEquiv a b p τ)).symm

theorem prodChar_homogeneous {ι : Type} [Fintype ι] (a b : ι → ℕ) :
    Homogeneous (∑ t, a t * b t) (fun p : Exponent d =>
      (Nat.card {y : ProdLabel a b d // ∀ i, (prodWt a b y i : ℤ) = p i} : ℤ)) := by
  intro p hp
  have hne : Nat.card {y : ProdLabel a b d // ∀ i, (prodWt a b y i : ℤ) = p i} ≠ 0 :=
    fun h => hp (by simp only [h, Nat.cast_zero])
  obtain ⟨⟨y,hy⟩⟩ := (Nat.card_pos_iff.mp (Nat.pos_of_ne_zero hne)).1
  refine ⟨fun i => ?_, ?_⟩
  · rw [← hy i]
    exact Int.natCast_nonneg _
  · calc ∑ i, p i = ∑ i : Fin (d+1), ((prodWt a b y i : ℕ) : ℤ) :=
          Finset.sum_congr rfl (fun i _ => (hy i).symm)
      _ = ((∑ i : Fin (d+1), prodWt a b y i : ℕ) : ℤ) := (Nat.cast_sum _ _).symm
      _ = ((∑ t, a t * b t : ℕ) : ℤ) :=
          congrArg (Nat.cast : ℕ → ℤ) (prodChar_coord_sum a b y)

end

end FixedRank.Series

