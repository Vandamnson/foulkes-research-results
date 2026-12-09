import ColumnGrid.Detect
import ColumnGrid.Tensor
import ColumnGrid.Support

/-! It suffices to test arbitrary site words with permuted row
histograms. A separate site type is allowed for each member. -/
namespace FixedRank.ColumnGrid
open Finset Radial Radial.Words RankLayer
noncomputable section
variable {a b d : ℕ} {R α : Type} [DecidableEq R] [Fintype α]

def counts (s : α → R) (w : Word α d) (r : R) (i : Ix d) : ℕ :=
  ∑ z, if s z = r ∧ i = w z then 1 else 0

theorem make_grid (u : R ≃ Fin a) (s : α → R) (hs : ∀ r, (∑ z, if s z = r then 1 else 0) = b) :
    ∃ e : α ≃ Fin a × Fin b, ∀ z, (e z).1 = u (s z) := by
  let t : Fin a × Fin b → Fin a := Prod.fst
  have he : degreeAt (u ∘ s) = degreeAt t := by
    funext i
    obtain ⟨r,rfl⟩ := u.surjective i
    rw [degreeAt,degreeAt,Fintype.sum_prod_type,sum_eq_single_of_mem (u r) (mem_univ _)]
    · simpa [t] using hs r
    · intro j _ hj
      simp [t,hj]
  exact match_sites he

theorem counts_grid (u : R ≃ Fin a) {s : α → R} (e : α ≃ Fin a × Fin b)
    (he : ∀ z, (e z).1 = u (s z)) (w : Grid a b d) (r : R) :
    counts s (w ∘ e) r = row w (u r) := by
  funext i
  have h : counts s (w ∘ e) r i =
      ∑ z : Fin a × Fin b, if z.1 = u r ∧ i = w z then 1 else 0 := by
    refine Fintype.sum_equiv e _ _ fun z => ?_
    simp [he]
  rw [h,Fintype.sum_prod_type,sum_eq_single_of_mem (u r) (mem_univ _)]
  · simp only [true_and,row,hist,Multiset.count_map,sum_boole,Nat.cast_id,Finset.card,Finset.filter_val]
  · intro j _ hj
    simp [hj]

theorem direct {ι : Type} [Fintype ι] {A : ι → Type}
    [∀ i, Fintype (A i)] [∀ i, DecidableEq (A i)]
    (u : R ≃ Fin a) {l : Shape d} (s : ∀ i, A i → R)
    (f : ∀ i, Space (A i) d) (w : ∀ i, Word (A i) d)
    (hs : ∀ i r, (∑ z, if s i z = r then 1 else 0) = b)
    (hf : ∀ i, RawHighest l (f i))
    (hw : ∀ j r, counts (s j) (w j) r ≠ pureRow b d)
    (hp : ∀ i, f i (w i) ≠ 0)
    (ht : ∀ i j (π : Equiv.Perm R) x, f i x ≠ 0 →
      (∀ r, counts (s i) x r = counts (s j) (w j) (π r)) → i = j ∧ f i x = 1) :
    Fintype.card ι ≤ dim a b (d:=d) (fun i => l i) := by
  choose e he using fun i => make_grid u (s i) (hs i)
  let F := fun i => relabel (e i) (f i)
  let W := fun i => w i ∘ (e i).symm
  have hw' (i : ι) : W i ∘ e i = w i := by funext z; simp [W]
  have hr (i : ι) (r : R) : counts (s i) (w i) r = row (W i) (u r) := by
    simpa only [hw'] using counts_grid u (e i) (he i) (W i) r
  refine dimension (f:=F) (w:=W) (fun i => (hf i).relabel_sites (e i)) ?_ ?_
  · intro j h
    obtain ⟨i,_,hi⟩ := Multiset.mem_map.mp h
    obtain ⟨r,rfl⟩ := u.surjective i
    exact hw j r ((hr j r).trans hi)
  · apply detects
    · intro i j ρ τ hn
      let π := (u.trans ρ).trans u.symm
      let E := (e i).trans (permGrid ρ τ)
      refine ht i j π (W j ∘ E) hn ?_
      intro r
      rw [hr]
      have he' : ∀ z, (E z).1 = (u.trans ρ) (s i z) := by
        intro z
        change ρ (e i z).1 = ρ (u (s i z))
        rw [he]
      rw [counts_grid (u.trans ρ) E he']
      simp [π]
    · intro i
      change f i (W i ∘ e i) ≠ 0
      rw [hw']
      exact hp i

end
end FixedRank.ColumnGrid
