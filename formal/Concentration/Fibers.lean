import Concentration.Character
import Mathlib.Data.Finsupp.Multiset

/-! The multiplicity of each letter determines a multiset. Group these
multiplicities by the first coordinate of a sigma type. -/
namespace FixedRank.Concentration
open Finset
noncomputable section
universe u v

abbrev Counts (ι : Type u) [Fintype ι] (a : ℕ) :=
  {m : ι → Fin (a+1) // ∑ i, (m i).val = a}

private theorem sum_counts {α : Type*} [Fintype α] [DecidableEq α] (s : Multiset α) :
    ∑ i, s.count i = s.card :=
  Multiset.sum_count_eq_card fun i _ => mem_univ i

private def fromCounts {α : Type*} [Fintype α] [DecidableEq α] {n : ℕ} (f : α → ℕ)
    (h : ∑ i, f i = n) : Sym α n :=
  (Sym.equivNatSumOfFintype α n).symm ⟨f,h⟩

private theorem count_fromCounts {α : Type*} [Fintype α] [DecidableEq α] {n : ℕ}
    (f : α → ℕ) (h : ∑ i, f i = n) (j : α) : (fromCounts f h).val.count j = f j :=
  congrFun (congrArg Subtype.val ((Sym.equivNatSumOfFintype α n).apply_symm_apply ⟨f,h⟩)) j

variable {ι : Type u} [Fintype ι] [DecidableEq ι]
variable (κ : ι → Type v) [∀ i, Fintype (κ i)] [∀ i, DecidableEq (κ i)]

private abbrev Parts (a : ℕ) :=
  Σ m : Counts ι a, (i : ι) → Sym (κ i) (m.val i).val

private def encode {a : ℕ} (s : Sym (Σ i, κ i) a) : Parts κ a := by
  let m (i : ι) := ∑ j : κ i, s.val.count ⟨i,j⟩
  have hm : ∑ i, m i = a :=
    (Fintype.sum_sigma (fun z : Σ i, κ i => s.val.count z)).symm.trans
      ((sum_counts s.val).trans s.property)
  let c : Counts ι a := ⟨fun i => ⟨m i, Nat.lt_succ_of_le
    ((single_le_sum (f := m) (fun j _ => Nat.zero_le (m j)) (mem_univ i)).trans_eq hm)⟩, hm⟩
  exact ⟨c, fun i => fromCounts (fun j : κ i => s.val.count ⟨i,j⟩) rfl⟩

private theorem encode_count {a : ℕ} (s : Sym (Σ i, κ i) a) (i : ι) (j : κ i) :
    ((encode κ s).2 i).val.count j = s.val.count ⟨i,j⟩ :=
  count_fromCounts _ _ _

omit [DecidableEq ι] [(i : ι) → Fintype (κ i)] [(i : ι) → DecidableEq (κ i)] in
private theorem parts_ext {a : ℕ} (x y : Parts κ a)
    (h : ∀ i, (x.2 i).val = (y.2 i).val) : x = y := by
  obtain ⟨m,f⟩ := x
  obtain ⟨n,g⟩ := y
  have he : m = n := by
    apply Subtype.ext
    funext i
    apply Fin.ext
    exact (f i).property.symm.trans ((congrArg Multiset.card (h i)).trans (g i).property)
  subst n
  exact congrArg (Sigma.mk m) (funext fun i => Sym.ext (h i))

def splitSym (a : ℕ) : Sym (Σ i, κ i) a ≃
    Σ m : Counts ι a, (i : ι) → Sym (κ i) (m.val i).val := by
  apply Equiv.ofBijective (encode κ)
  constructor
  · intro x y h
    apply Sym.ext
    apply Multiset.ext.mpr
    rintro ⟨i,j⟩
    exact (encode_count κ x i j).symm.trans
      ((congrArg (fun z : Parts κ a => (z.2 i).val.count j) h).trans (encode_count κ y i j))
  · rintro ⟨m,f⟩
    let c (z : Σ i, κ i) := (f z.1).val.count z.2
    have hc : ∑ z, c z = a := by
      rw [Fintype.sum_sigma]
      exact (sum_congr rfl fun i _ => (sum_counts (f i).val).trans (f i).property).trans m.property
    let s := fromCounts c hc
    refine ⟨s, parts_ext κ _ _ fun i => Multiset.ext.mpr fun j => ?_⟩
    exact (encode_count κ s i j).trans (count_fromCounts c hc ⟨i,j⟩)

theorem splitSym_count {a : ℕ} (s : Sym (Σ i, κ i) a) (i : ι) (j : κ i) :
    ((splitSym κ a s).2 i).val.count j = s.val.count ⟨i,j⟩ :=
  encode_count κ s i j

theorem splitSym_counts {a : ℕ} (s : Sym (Σ i, κ i) a) (i : ι) :
    ((splitSym κ a s).1.val i).val = s.val.countP (fun x => x.1 = i) := by
  change (∑ k : κ i, s.val.count ⟨i,k⟩) = _
  rw [Multiset.countP_eq_card_filter, ← sum_counts, Fintype.sum_sigma]
  simp_rw [Multiset.count_filter]
  have he (j : ι) :
      (∑ k : κ j, if j = i then s.val.count ⟨j,k⟩ else 0) =
        if j = i then (∑ k : κ j, s.val.count ⟨j,k⟩) else 0 := by
    by_cases hj : j = i
    · simp only [ite_eq_left hj]
    · simp only [ite_eq_right hj, sum_const_zero]
  simp only [he, Fintype.sum_ite_eq']

private theorem mass_counts {α : Type*} [Fintype α] [DecidableEq α]
    (w : α → ℝ) (s : Multiset α) : mass w s = ∏ x, w x ^ s.count x := by
  rw [mass, prod_multiset_map_count]
  refine prod_subset (subset_univ _) fun x _ hx => ?_
  rw [Multiset.count_eq_zero.mpr (fun hm => hx (Multiset.mem_toFinset.mpr hm)), pow_zero]

theorem mass_fiber {a : ℕ} (w : (Σ i, κ i) → ℝ) (s : Sym (Σ i, κ i) a) :
    mass w s.val = ∏ i, mass (fun j => w ⟨i,j⟩) ((splitSym κ a s).2 i).val := by
  rw [mass_counts, Fintype.prod_sigma]
  refine prod_congr rfl fun i _ => ?_
  rw [mass_counts]
  exact prod_congr rfl fun j _ => congrArg (fun n : ℕ => w ⟨i,j⟩ ^ n)
    (splitSym_count κ s i j).symm

end
end FixedRank.Concentration
