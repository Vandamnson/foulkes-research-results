import Series.Products
import Series.Refine
import FixedRank.PackDelete

/-! Separate one row of a rectangular factor, leaving an arbitrary
finite family of other factors untouched. The finer packing records
the detached row and the multiset of remaining rows independently. -/

namespace FixedRank.Radial.Words
open Finset

variable {ι : Type} {d : ℕ}

/-- Add one distinguished entry at the front of an indexed family. -/
abbrev addFactor (k : ℕ) (a : ι → ℕ) : Option ι → ℕ
  | none => k
  | some t => a t

private abbrev wholeSites (m j : ℕ) (a b : ι → ℕ) :=
  ProdSite (addFactor (m+1) a) (addFactor j b)

private abbrev splitSites (m j : ℕ) (a b : ι → ℕ) :=
  ProdSite (addFactor 1 (addFactor m a)) (addFactor j (addFactor j b))

private def splitTo (m j : ℕ) (a b : ι → ℕ) :
    wholeSites m j a b → splitSites m j a b
  | ⟨none, r, c⟩ =>
      Fin.cases (motive := fun _ : Fin (m+1) => splitSites m j a b)
        ⟨none, (0 : Fin 1), c⟩ (fun i => ⟨some none, i, c⟩) r
  | ⟨some t, z⟩ => ⟨some (some t), z⟩

private def splitFrom (m j : ℕ) (a b : ι → ℕ) :
    splitSites m j a b → wholeSites m j a b
  | ⟨none, _, c⟩ => ⟨none, (0 : Fin (m+1)), c⟩
  | ⟨some none, r, c⟩ => ⟨none, Fin.succ r, c⟩
  | ⟨some (some t), z⟩ => ⟨some t, z⟩

private def splitEquiv (m j : ℕ) (a b : ι → ℕ) :
    wholeSites m j a b ≃ splitSites m j a b where
  toFun := splitTo m j a b
  invFun := splitFrom m j a b
  left_inv := by
    rintro ⟨t, r, c⟩
    cases t with
    | none =>
      change Fin (m+1) at r
      cases r using Fin.cases <;> rfl
    | some t => rfl
  right_inv := by
    rintro ⟨t, r, c⟩
    cases t with
    | none =>
      change Fin 1 at r
      have hr : r = 0 := Subsingleton.elim _ _
      subst r
      rfl
    | some t => cases t <;> rfl

private theorem pack_one {j : ℕ} (w : Grid 1 j d) : pack w = {row w 0} := by
  simp only [pack, show (univ : Finset (Fin 1)) = {0} by decide,
    Finset.singleton_val, Multiset.map_singleton]

private theorem split_refines (m j : ℕ) (a b : ι → ℕ)
    (w v : Word (splitSites m j a b) d)
    (h : prodPack (addFactor 1 (addFactor m a)) (addFactor j (addFactor j b)) w =
         prodPack (addFactor 1 (addFactor m a)) (addFactor j (addFactor j b)) v) :
    prodPack (addFactor (m+1) a) (addFactor j b) (w ∘ splitEquiv m j a b) =
      prodPack (addFactor (m+1) a) (addFactor j b) (v ∘ splitEquiv m j a b) := by
  funext t
  apply Subtype.ext
  cases t with
  | some t => exact congrArg Subtype.val (congrFun h (some (some t)))
  | none =>
    have h₀ := congrArg Subtype.val (congrFun h none)
    have hs := congrArg Subtype.val (congrFun h (some none))
    change pack (fun z : Fin 1 × Fin j => w ⟨none, z⟩) =
      pack (fun z : Fin 1 × Fin j => v ⟨none, z⟩) at h₀
    rw [pack_one, pack_one, Multiset.singleton_inj] at h₀
    change pack (fun z : Fin (m+1) × Fin j => w (splitEquiv m j a b ⟨none, z⟩)) =
      pack (fun z : Fin (m+1) × Fin j => v (splitEquiv m j a b ⟨none, z⟩))
    rw [pack_delete 0, pack_delete 0]
    exact congrArg₂ Multiset.cons h₀ hs

/-- In any finite product, replacing `h_{m+1}[h_j]` by
`h_1[h_j] * h_m[h_j]` weakly increases every Schur coefficient. -/
theorem split_block [Fintype ι] [DecidableEq ι] (m j : ℕ) (a b : ι → ℕ)
    (l : Shape d) (hl : Antitone l) :
    fiberSchur (prodWt (addFactor (m+1) a) (addFactor j b)) l ≤
      fiberSchur (prodWt (addFactor 1 (addFactor m a)) (addFactor j (addFactor j b))) l := by
  let a₁ := addFactor (m+1) a
  let b₁ := addFactor j b
  let a₂ := addFactor 1 (addFactor m a)
  let b₂ := addFactor j (addFactor j b)
  let _ := prodLabel_finite a₁ b₁ d
  let _ := prodLabel_finite a₂ b₂ d
  exact fiber_schur_refine (prodPack a₁ b₁) (prodWt a₁ b₁)
    (prodPack_surjective a₁ b₁) (prodPack_count a₁ b₁) (prodPack_reindex a₁ b₁)
    (prodPack a₂ b₂) (prodWt a₂ b₂)
    (prodPack_surjective a₂ b₂) (prodPack_count a₂ b₂) (prodPack_reindex a₂ b₂)
    (splitEquiv m j a b) (split_refines m j a b) l hl

end FixedRank.Radial.Words
