import Concentration.Origin
import Concentration.Retain

/-! Concentration with a distinguished unit letter on an arbitrary
finite alphabet. Relabeling preserves both parts of the retained event. -/
namespace FixedRank.Concentration
open Finset
variable {ι κ : Type*} [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ]

noncomputable def tiltAt (o : ι) (w : ι → ℝ) (a : ℕ) : ℝ :=
  zstar (w ∘ enumeration o) a

omit [Fintype ι] [Fintype κ] in
theorem markedCount_relabel (e : κ ≃ ι) (P : Finset ι) (s : Multiset κ) :
    markedCount (P.map e.symm.toEmbedding) s = markedCount P (s.map e) := by
  unfold markedCount
  rw [Multiset.filter_map, Multiset.card_map]
  apply congrArg Multiset.card
  exact Multiset.filter_congr fun _ _ => mem_map_equiv

omit [Fintype ι] [Fintype κ] in
theorem retained_relabel (e : κ ≃ ι) (P T : Finset ι) (m : ℕ) {a : ℕ} (s : Sym κ a) :
    Retained (P.map e.symm.toEmbedding) (T.map e.symm.toEmbedding) m s ↔
      Retained P T m (Sym.equivCongr e s) := by
  change (m < markedCount (P.map e.symm.toEmbedding) s.val ∧
      ∀ j ∈ T.map e.symm.toEmbedding, j ∉ s.val) ↔
    (m < markedCount P (s.val.map e) ∧ ∀ i ∈ T, i ∉ s.val.map e)
  rw [markedCount_relabel]
  refine and_congr Iff.rfl ⟨?_, ?_⟩
  · intro h i hi hin
    obtain ⟨j, hj, rfl⟩ := Multiset.mem_map.mp hin
    exact h j (mem_map_equiv.mpr hi) hj
  · intro h j hj hin
    exact h (e j) (mem_map_equiv.mp hj) ((Multiset.mem_map_of_injective e.injective).mpr hin)

theorem retained_sum_relabel (e : κ ≃ ι) (P T : Finset ι) (w : ι → ℝ) (a m : ℕ) :
    (∑ s : Sym κ a with Retained (P.map e.symm.toEmbedding) (T.map e.symm.toEmbedding) m s,
      mass (w ∘ e) s.val) = ∑ s : Sym ι a with Retained P T m s, mass w s.val := by
  refine Eq.trans ?_ (filtered_equiv e w (Retained P T m : Sym ι a → Prop))
  apply sum_congr _ (fun _ _ => rfl)
  ext s
  simp only [mem_filter, mem_univ, true_and]
  exact retained_relabel e P T m s

omit [Fintype ι] [DecidableEq ι] [Fintype κ] [DecidableEq κ] in
private theorem weight_relabel (e : κ ≃ ι) (P : Finset ι) (w : ι → ℝ) :
    (∑ j ∈ P.map e.symm.toEmbedding, (w ∘ e) j) = ∑ i ∈ P, w i := by
  rw [sum_map]
  exact sum_congr rfl fun i _ => congrArg w (e.apply_symm_apply i)

theorem retained_any {a : ℕ} (o : ι) (P T : Finset ι) (w : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1) (h1 : w o = 1)
    (ho : o ∉ P) (ha : 0 < a) (m : ℕ) :
    (1 - lowError (tiltAt o w a) (∑ i ∈ P, w i) (Fintype.card ι) a m -
      (∑ i ∈ T, w i) * tiltAt o w a) * charSum w a ≤
      ∑ s : Sym ι a with Retained P T m s, mass w s.val := by
  let e := enumeration o
  have hel : e (Fin.last (rest o)) = o := enum_last o
  have hl : (w ∘ e) (Fin.last (rest o)) = 1 := (congrArg w hel).trans h1
  have hn : Fin.last (rest o) ∉ P.map e.symm.toEmbedding := fun h =>
    ho (hel ▸ (mem_map_equiv.mp h : e (Fin.last (rest o)) ∈ P))
  have hb := retained_bound (P.map e.symm.toEmbedding) (T.map e.symm.toEmbedding)
    (w ∘ e) (fun j => hw (e j)) hl hn ha m
  have hc := hb.trans_eq (retained_sum_relabel e P T w a m)
  rw [weight_relabel e P w, weight_relabel e T w, charSum_equiv e w a] at hc
  change (1 - lowError (tiltAt o w a) (∑ i ∈ P, w i) (rest o + 1) a m -
    (∑ i ∈ T, w i) * tiltAt o w a) * charSum w a ≤ _ at hc
  rwa [rest_succ o] at hc

end FixedRank.Concentration
