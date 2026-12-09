import Allocation.Refinement

/-! Splitting the rows of a rectangle records two multisets instead of
their union. The resulting refinement also splits a single complete factor
into two complete factors, using the description by degree-one rows. -/
namespace FixedRank.Allocation
open Radial.Words Finset
noncomputable section
variable {ι : Type} {d : ℕ}

private abbrev joinedSites (m n j : ℕ) (a b : ι → ℕ) :=
  ProdSite (addFactor (m+n) a) (addFactor j b)

private abbrev separatedSites (m n j : ℕ) (a b : ι → ℕ) :=
  ProdSite (addFactor m (addFactor n a)) (addFactor j (addFactor j b))

private def separate (m n j : ℕ) (a b : ι → ℕ) :
    joinedSites m n j a b → separatedSites m n j a b
  | ⟨none, r, c⟩ =>
      Fin.addCases (motive := fun _ : Fin (m+n) => separatedSites m n j a b)
        (fun i => ⟨none, i, c⟩) (fun i => ⟨some none, i, c⟩) r
  | ⟨some t, z⟩ => ⟨some (some t), z⟩

private def joinRows (m n j : ℕ) (a b : ι → ℕ) :
    separatedSites m n j a b → joinedSites m n j a b
  | ⟨none, r, c⟩ => ⟨none, Fin.castAdd n r, c⟩
  | ⟨some none, r, c⟩ => ⟨none, Fin.natAdd m r, c⟩
  | ⟨some (some t), z⟩ => ⟨some t, z⟩

private def separateEquiv (m n j : ℕ) (a b : ι → ℕ) :
    joinedSites m n j a b ≃ separatedSites m n j a b where
  toFun := separate m n j a b
  invFun := joinRows m n j a b
  left_inv := by
    rintro ⟨t, r, c⟩
    cases t with
    | none =>
      change Fin (m+n) at r
      cases r using Fin.addCases <;> simp [separate, joinRows]
    | some t => rfl
  right_inv := by
    rintro ⟨t, r, c⟩
    cases t with
    | none => simp [joinRows, separate]
    | some t =>
      cases t with
      | none => simp [joinRows, separate]
      | some t => rfl

private theorem pack_as_sum {m j : ℕ} (w : Grid m j d) :
    pack w = ∑ r, ({row w r} : Multiset (Shape d)) := by
  have h := Multiset.sum_map_singleton (pack w)
  rw [pack, Multiset.map_map] at h
  exact h.symm

private theorem pack_join (m n j : ℕ) (a b : ι → ℕ)
    (w : Word (separatedSites m n j a b) d) :
    pack (fun z : Fin (m+n) × Fin j => w (separateEquiv m n j a b ⟨none, z⟩)) =
      pack (fun z : Fin m × Fin j => w ⟨none, z⟩) +
      pack (fun z : Fin n × Fin j => w ⟨some none, z⟩) := by
  rw [pack_as_sum, pack_as_sum, pack_as_sum, Fin.sum_univ_add]
  simp [row, separateEquiv, separate]

private theorem separate_refines (m n j : ℕ) (a b : ι → ℕ)
    (w v : Word (separatedSites m n j a b) d)
    (h : prodPack (addFactor m (addFactor n a)) (addFactor j (addFactor j b)) w =
         prodPack (addFactor m (addFactor n a)) (addFactor j (addFactor j b)) v) :
    prodPack (addFactor (m+n) a) (addFactor j b) (w ∘ separateEquiv m n j a b) =
      prodPack (addFactor (m+n) a) (addFactor j b) (v ∘ separateEquiv m n j a b) := by
  funext t
  apply Subtype.ext
  cases t with
  | some t => exact congrArg Subtype.val (congrFun h (some (some t)))
  | none =>
    change pack (fun z : Fin (m+n) × Fin j => w (separateEquiv m n j a b ⟨none, z⟩)) =
      pack (fun z : Fin (m+n) × Fin j => v (separateEquiv m n j a b ⟨none, z⟩))
    rw [pack_join, pack_join]
    exact congrArg₂ (· + ·) (congrArg Subtype.val (congrFun h none))
      (congrArg Subtype.val (congrFun h (some none)))

private theorem split_rows [Fintype ι] [DecidableEq ι] (m n j : ℕ) (a b : ι → ℕ)
    (t : Shape d) (ht : Antitone t) :
    fiberSchur (prodWt (addFactor (m+n) a) (addFactor j b)) t ≤
      fiberSchur (prodWt (addFactor m (addFactor n a)) (addFactor j (addFactor j b))) t := by
  let a₁ := addFactor (m+n) a
  let b₁ := addFactor j b
  let a₂ := addFactor m (addFactor n a)
  let b₂ := addFactor j (addFactor j b)
  let _ := prodLabel_finite a₁ b₁ d
  let _ := prodLabel_finite a₂ b₂ d
  exact fiber_schur_refine (prodPack a₁ b₁) (prodWt a₁ b₁)
    (prodPack_surjective a₁ b₁) (prodPack_count a₁ b₁) (prodPack_reindex a₁ b₁)
    (prodPack a₂ b₂) (prodWt a₂ b₂)
    (prodPack_surjective a₂ b₂) (prodPack_count a₂ b₂) (prodPack_reindex a₂ b₂)
    (separateEquiv m n j a b) (separate_refines m n j a b) t ht

theorem value_split_rows (u : Multiset (ℕ × ℕ)) (m n j : ℕ) {t : Shape d}
    (ht : Antitone t) :
    value ((m+n,j) ::ₘ u) t ≤ value ((m,j) ::ₘ (n,j) ::ₘ u) t := by
  classical
  obtain ⟨ι,fi,a,b,rfl⟩ := realize u
  let _ := fi
  have h := split_rows m n j a b t ht
  rw [← value_rectangles, ← value_rectangles, rectangles_option,
    rectangles_option, rectangles_option] at h
  exact h

theorem value_split_row (u : Multiset (ℕ × ℕ)) (m j : ℕ) {t : Shape d}
    (ht : Antitone t) :
    value ((1,m+j) ::ₘ u) t ≤ value ((1,m) ::ₘ (1,j) ::ₘ u) t := by
  have h := value_split_rows u m j 1 ht
  rw [value_linear u (m+j), value_linear ((j,1) ::ₘ u) m,
    Multiset.cons_swap (1,m) (j,1) u, value_linear ((1,m) ::ₘ u) j,
    Multiset.cons_swap (1,j) (1,m) u] at h
  exact h

theorem value_split_linear (u : Multiset (ℕ × ℕ)) (m : ℕ) {t : Shape d}
    (ht : Antitone t) :
    value ((m+2,1) ::ₘ u) t ≤ value ((1,2) ::ₘ (m,1) ::ₘ u) t := by
  have h := value_split_rows u m 2 1 ht
  rw [Multiset.cons_swap (m,1) (2,1) u, value_linear ((m,1) ::ₘ u) 2] at h
  exact h

end
end FixedRank.Allocation
