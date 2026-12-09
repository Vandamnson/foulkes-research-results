import FixedRank.Coefficients
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Unit-vector decomposition drafted with Claude Code. -/
namespace FixedRank

variable {d : ℕ}

/-- The `i`-th coordinate unit vector. -/
def unitVec (i : Fin d) : Slot d := (Pi.single i 1 : Fin d → ℕ)

/-- The canonical unit decomposition: `v i` copies of each `unitVec i`. -/
def units (v : Slot d) : Multiset (Slot d) :=
  ∑ i, Multiset.replicate (v i) (unitVec i)

/-! ### Generic finset-sum lemmas for multisets -/

lemma multiset_sum_finset_sum {ι M : Type*} [AddCommMonoid M]
    (s : Finset ι) (f : ι → Multiset M) :
    (∑ i ∈ s, f i).sum = ∑ i ∈ s, (f i).sum := by
  classical
  refine Finset.induction_on s ?_ ?_
  · simp
  · intro a t ha ih
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Multiset.sum_add, ih]

lemma card_finset_sum {ι α : Type*} (s : Finset ι) (f : ι → Multiset α) :
    Multiset.card (∑ i ∈ s, f i) = ∑ i ∈ s, Multiset.card (f i) := by
  classical
  refine Finset.induction_on s ?_ ?_
  · simp
  · intro a t ha ih
    rw [Finset.sum_insert ha, Finset.sum_insert ha, Multiset.card_add, ih]

lemma forall_mem_finset_sum {ι α : Type*} (p : α → Prop) (s : Finset ι)
    (f : ι → Multiset α) (h : ∀ i, ∀ a ∈ f i, p a) :
    ∀ a ∈ ∑ i ∈ s, f i, p a := by
  classical
  refine Finset.induction_on s ?_ ?_
  · intro a ha
    simp at ha
  · intro j t hj ih a ha
    rw [Finset.sum_insert hj, Multiset.mem_add] at ha
    rcases ha with ha | ha
    · exact h j a ha
    · exact ih a ha

/-! ### Unit vectors -/

lemma mass_unitVec (i : Fin d) : mass (unitVec i) = 1 := by
  simp [mass, unitVec, Pi.single_apply]

lemma eq_single_of_mass_eq_one {w : Slot d} (hw : mass w = 1) :
    ∃ i, w = unitVec i := by
  have hs : ∑ k, w k = 1 := hw
  obtain ⟨i, hi⟩ : ∃ i, w i ≠ 0 := by
    refine Classical.byContradiction fun h => ?_
    have h0 : ∀ k, w k = 0 := fun k =>
      Classical.byContradiction fun hk => h ⟨k, hk⟩
    rw [Finset.sum_eq_zero (fun k _ => h0 k)] at hs
    omega
  have hle : ∀ k, w k ≤ 1 := fun k =>
    calc w k ≤ ∑ l, w l :=
          Finset.single_le_sum (fun l _ => Nat.zero_le (w l)) (Finset.mem_univ k)
      _ = 1 := hs
  refine ⟨i, funext fun j => ?_⟩
  unfold unitVec
  by_cases hj : j = i
  · rw [hj, Pi.single_eq_same]
    have := hle i
    omega
  · have hpair : w j + w i ≤ 1 :=
      calc w j + w i = ∑ l ∈ ({j, i} : Finset (Fin d)), w l := (Finset.sum_pair hj).symm
        _ ≤ ∑ l, w l := Finset.sum_le_sum_of_subset (Finset.subset_univ _)
        _ = 1 := hs
    rw [Pi.single_eq_of_ne hj]
    omega

/-! ### The decomposition map -/

lemma units_zero : units (0 : Slot d) = 0 := by
  simp [units]

lemma units_add (v w : Slot d) : units (v + w) = units v + units w := by
  simp only [units, Pi.add_apply, Multiset.replicate_add, Finset.sum_add_distrib]

/-- The decomposition as an additive monoid hom. -/
def unitsHom : Slot d →+ Multiset (Slot d) where
  toFun := units
  map_zero' := units_zero
  map_add' := units_add

lemma unitsHom_apply (v : Slot d) : unitsHom v = units v := rfl

lemma units_sum (v : Slot d) : (units v).sum = v := by
  rw [units, multiset_sum_finset_sum]
  simp only [Multiset.sum_replicate]
  funext j
  simp [Finset.sum_apply, unitVec, Pi.single_apply]

lemma card_units (v : Slot d) : Multiset.card (units v) = mass v := by
  rw [units, card_finset_sum]
  simp only [Multiset.card_replicate]
  rfl

lemma units_unitVec (i : Fin d) : units (unitVec i) = {unitVec i} := by
  rw [units, Finset.sum_eq_single i]
  · simp [unitVec]
  · intro k _ hk
    simp [unitVec, hk]
  · intro h
    exact absurd (Finset.mem_univ i) h

lemma units_of_mass_eq_one {w : Slot d} (hw : mass w = 1) : units w = {w} := by
  obtain ⟨i, rfl⟩ := eq_single_of_mass_eq_one hw
  exact units_unitVec i

/-- The decomposition map fixes any multiset of units. -/
lemma units_multiset_sum (s : Multiset (Slot d)) (hs : ∀ w ∈ s, mass w = 1) :
    units s.sum = s := by
  revert hs
  refine Multiset.induction_on s ?_ ?_
  · intro _
    rw [Multiset.sum_zero, units_zero]
  · intro a t ih h
    rw [Multiset.sum_cons, units_add, units_of_mass_eq_one (h a (by simp)),
      ih (fun w hw => h w (Multiset.mem_cons_of_mem hw)), Multiset.singleton_add]

lemma eq_units_of_sum {v : Slot d} {s : Multiset (Slot d)}
    (hsum : s.sum = v) (hmass : ∀ w ∈ s, mass w = 1) : s = units v := by
  rw [← hsum, units_multiset_sum s hmass]

/-! ### Main results -/

theorem unit_decomposition (v : Slot d) :
    ∃! s : Multiset (Slot d), s.sum = v ∧ ∀ w ∈ s, mass w = 1 := by
  refine ⟨units v, ⟨units_sum v, ?_⟩, fun s hs => eq_units_of_sum hs.1 hs.2⟩
  intro w hw
  rw [units] at hw
  refine forall_mem_finset_sum (fun w => mass w = 1) Finset.univ (fun i => Multiset.replicate (v i) (unitVec i)) ?_ w hw
  intro i a ha
  obtain ⟨_, rfl⟩ := Multiset.mem_replicate.1 ha
  exact mass_unitVec i

theorem card_eq_mass_of_unit_decomposition {v : Slot d} {s : Multiset (Slot d)}
    (hsum : s.sum = v) (hmass : ∀ w ∈ s, mass w = 1) :
    Multiset.card s = mass v := by
  rw [eq_units_of_sum hsum hmass, card_units]

end FixedRank

