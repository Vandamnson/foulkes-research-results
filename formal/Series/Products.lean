import Series.Fibers

/-! Products of complete plethysms. Each factor has its own rectangular
grid, with row and within-row permutations independent across factors.
Taking all sites together gives one word and one total weight. -/

namespace FixedRank.Radial.Words
open Finset

variable {ι : Type} {d : ℕ}

/-- Labels in the monomial expansion of the product of the factors
`h_{a t}[h_{b t}]`, before collecting equal weights. -/
abbrev ProdLabel (a b : ι → ℕ) (d : ℕ) :=
  (t : ι) → {s : Multiset (Shape d) // s.card = a t ∧ ∀ v ∈ s, mass v = b t}

abbrev ProdSite (a b : ι → ℕ) := Σ t : ι, Fin (a t) × Fin (b t)

def prodWt [Fintype ι] (a b : ι → ℕ) (y : ProdLabel a b d) : Shape d :=
  ∑ t, (y t).val.sum

private def block (a b : ι → ℕ) (w : Word (ProdSite a b) d) (t : ι) :
    Grid (a t) (b t) d := fun z => w ⟨t,z⟩

def prodPack (a b : ι → ℕ) (w : Word (ProdSite a b) d) : ProdLabel a b d :=
  fun t => ⟨pack (block a b w t), pack_spec _⟩

theorem prodPack_surjective (a b : ι → ℕ) :
    Function.Surjective (prodPack (d := d) a b) := by
  intro y
  choose w hw using fun t => pack_onto (y t).val (y t).property.1 (y t).property.2
  refine ⟨fun z => w z.1 z.2, ?_⟩
  funext t
  exact Subtype.ext (hw t)

theorem prodLabel_finite [Fintype ι] (a b : ι → ℕ) (d : ℕ) :
    Finite (ProdLabel a b d) := by
  classical
  exact Finite.of_surjective _ (prodPack_surjective (d := d) a b)

private theorem pack_count {m n : ℕ} (w : Grid m n d) (i : Ix d) :
    (pack w).sum i = ∑ z : Fin m × Fin n, if w z = i then 1 else 0 := by
  have hsum : (pack w).sum = ∑ r, row w r := rfl
  rw [hsum, Finset.sum_apply, Fintype.sum_prod_type]
  refine sum_congr rfl fun r _ => ?_
  simp only [row, hist, Multiset.count_map, eq_comm (a := i),
    sum_boole, Nat.cast_id, Finset.card, Finset.filter_val]

theorem prodPack_count [Fintype ι] (a b : ι → ℕ) (w : Word (ProdSite a b) d)
    (i : Ix d) : prodWt a b (prodPack a b w) i =
      ∑ s : ProdSite a b, if w s = i then 1 else 0 := by
  rw [prodWt, Finset.sum_apply, Fintype.sum_sigma]
  exact sum_congr rfl fun t _ => pack_count (block a b w t) i

theorem prodPack_reindex (a b : ι → ℕ) (w v : Word (ProdSite a b) d)
    (h : prodPack a b w = prodPack a b v) :
    ∃ π : Equiv.Perm (ProdSite a b), w ∘ π = v ∧
      ∀ u : Word (ProdSite a b) d, prodPack a b (u ∘ π) = prodPack a b u := by
  have hb (t : ι) : pack (block a b w t) = pack (block a b v t) :=
    congrArg Subtype.val (congrFun h t)
  choose ρ τ he using fun t => pack_reindex (hb t)
  refine ⟨Equiv.sigmaCongrRight (fun t => permGrid (ρ t) (τ t)), ?_, ?_⟩
  · funext z
    exact he z.1 z.2.1 z.2.2
  · intro u
    funext t
    exact Subtype.ext (pack_perm (ρ t) (τ t) (block a b u t))

/-- The coefficient of every dominant Schur weight in a finite product
of complete plethysms is nonnegative, including empty products. -/
theorem prod_schur_nonneg [Fintype ι] [DecidableEq ι] (a b : ι → ℕ)
    (l : Shape d) (hl : Antitone l) :
    0 ≤ ∑ σ : Perm d, (Equiv.Perm.sign σ : ℤ) *
      (Nat.card {y : ProdLabel a b d // ∀ i, (prodWt a b y i : ℤ) =
        shifted l i + (σ i).val} : ℤ) := by
  let _ := prodLabel_finite a b d
  exact fiber_schur_nonneg (prodPack a b) (prodWt a b)
    (prodPack_surjective a b) (prodPack_count a b) (prodPack_reindex a b) l hl

end FixedRank.Radial.Words
