import FixedRank.Increment
import FixedRank.Units

/-! The first layer beyond stable first-row equality. The only unmatched
source configuration has one oversized slot. The only unmatched target
configuration splits its weight into single letters. This pairing works
for each Weyl summand separately, in any number of variables. -/

namespace FixedRank
open Multiset
variable {d a b : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}

private theorem sum_bounds {c e : ℕ} {s : Multiset (Slot d)}
    (h : Fits c e s) (hσ : Shift l σ s) (ht : mass (tail l) ≤ a+1) :
    s.card ≤ mass s.sum ∧ mass s.sum ≤ a + 1 := by
  have := shift_mass hσ
  exact ⟨size_le_mass (fun v hv => (h.2 v hv).1), by omega⟩

theorem inner_singleton (ht : mass (tail l) ≤ a+1) (x : Extra a b a l σ) :
    x.val.val = {x.val.val.sum} ∧ mass x.val.val.sum = a+1 := by
  have hm := (sum_bounds x.val.property.1 x.val.property.2 ht).2
  obtain ⟨v,hv,hlarge⟩ := inner_extra x
  have hp : ∀ w ∈ x.val.val, 0 < mass w := fun w hw => (x.val.property.1.2 w hw).1
  generalize x.val.val = s at *
  obtain ⟨t,rfl⟩ := exists_cons_of_mem hv
  rw [mass_cons] at hm
  have hc := size_le_mass (s := t) (fun w hw => hp w (mem_cons_of_mem hw))
  have hz : t = 0 := card_eq_zero.mp (by omega)
  subst t
  simp [show mass v = a+1 by omega]

theorem outer_units (ht : mass (tail l) ≤ a+1) (x : Extra b a a l σ) :
    units x.val.val.sum = x.val.val ∧ mass x.val.val.sum = a+1 := by
  obtain ⟨hlo,hhi⟩ := sum_bounds x.val.property.1 x.val.property.2 ht
  have hn := outer_extra x
  refine ⟨units_multiset_sum _ ?_, by omega⟩
  intro v hv
  have hp : ∀ w ∈ x.val.val, 0 < mass w := fun w hw => (x.val.property.1.2 w hw).1
  generalize x.val.val = s at *
  obtain ⟨t,rfl⟩ := exists_cons_of_mem hv
  have hc := size_le_mass (s := t) (fun w hw => hp w (mem_cons_of_mem hw))
  have hv' := hp v (mem_cons_self _ _)
  rw [mass_cons] at hhi
  rw [card_cons] at hn
  omega

theorem units_mem_one (v : Slot d) : ∀ w ∈ units v, mass w = 1 := by
  obtain ⟨s,⟨he,hm⟩,_⟩ := unit_decomposition v
  rw [← eq_units_of_sum he hm]
  exact hm

def boundaryEquiv (ha : 1 ≤ a) (hab : a < b) (ht : mass (tail l) ≤ a+1)
    (σ : Equiv.Perm (Fin (d+1))) :
    Extra a b a l σ ≃ Extra b a a l σ where
  toFun x := ⟨⟨units x.val.val.sum, by
    have he := (inner_singleton ht x).2
    refine ⟨⟨by rw [card_units, he]; omega, fun v hv => ?_⟩, ?_⟩
    · rw [units_mem_one _ v hv]; omega
    · unfold Shift
      rw [units_sum]
      exact x.val.property.2⟩, by
      intro h
      have hc : (units x.val.val.sum).card ≤ a := h.1
      rw [card_units, (inner_singleton ht x).2] at hc
      omega⟩
  invFun y := ⟨⟨{y.val.val.sum}, by
    refine ⟨⟨by simpa using ha, ?_⟩, ?_⟩
    · intro v hv
      rw [mem_singleton.mp hv, (outer_units ht y).2]
      omega
    · unfold Shift
      rw [sum_singleton]
      exact y.val.property.2⟩, by
      intro h
      have hc : mass y.val.val.sum ≤ a := (h.2 _ (mem_singleton_self _)).2
      rw [(outer_units ht y).2] at hc
      omega⟩
  left_inv x := by
    apply Subtype.ext
    apply Subtype.ext
    change ({(units x.val.val.sum).sum} : Multiset (Slot d)) = x.val.val
    rw [units_sum]
    exact (inner_singleton ht x).1.symm
  right_inv y := by
    apply Subtype.ext
    apply Subtype.ext
    change units ({y.val.val.sum} : Multiset (Slot d)).sum = y.val.val
    rw [sum_singleton]
    exact (outer_units ht y).1

theorem first_boundary_coeff (ha : 1 ≤ a) (hab : a ≤ b) (ht : mass (tail l) ≤ a+1) :
    coeff a b l = coeff b a l := by
  rcases hab.eq_or_lt with rfl | h
  · rfl
  rw [coeff_split le_rfl h.le l, coeff_split h.le le_rfl l]
  congr 1
  unfold increment
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [Nat.card_congr (boundaryEquiv ha h ht σ)]

end FixedRank

/-! The signed difference stops changing once the larger parameter is at
least the tail mass minus one. The last source and target layers cancel
separately at each Weyl permutation. Neither individual coefficient is
assumed constant at the penultimate step. -/

namespace FixedRank
open Multiset
variable {a b k d : ℕ} {l : Shape d} {σ : Equiv.Perm (Fin (d+1))}

private def cutRect (a b k : ℕ) (l : Shape d) (σ : Equiv.Perm (Fin (d+1))) :
    {x : Config a b l σ // Fits k k x.val} ≃ Config (min a k) (min b k) l σ where
  toFun x := ⟨x.val.val, ⟨le_min x.val.property.1.1 x.property.1, fun v hv =>
    ⟨(x.property.2 v hv).1, le_min (x.val.property.1.2 v hv).2
      (x.property.2 v hv).2⟩⟩, x.val.property.2⟩
  invFun x := ⟨⟨x.val,x.property.1.mono (min_le_left _ _) (min_le_left _ _),x.property.2⟩,
    x.property.1.mono (min_le_right _ _) (min_le_right _ _)⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem cut_coeff (a b k : ℕ) (l : Shape d) :
    coeff a b l = coeff (min a k) (min b k) l + increment a b k l := by
  classical
  unfold coeff increment
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [Nat.card_congr (Equiv.sumCompl (fun x : Config a b l σ => Fits k k x.val)).symm,
     Nat.card_sum, Nat.card_congr (cutRect a b k l σ), Nat.cast_add, mul_add]

private def innerCut (ha : 1 ≤ a) (hak : a ≤ k) (ht : mass (tail l) ≤ k+1) :
    Extra a b k l σ ≃ Extra k b k l σ where
  toFun x := ⟨⟨x.val.val, x.val.property.1.mono hak le_rfl,x.val.property.2⟩,x.property⟩
  invFun x := ⟨⟨x.val.val, ⟨by rw [(inner_singleton ht x).1]; simpa using ha,
    x.val.property.1.2⟩,x.val.property.2⟩,x.property⟩
  left_inv _ := rfl
  right_inv _ := rfl

private def outerCut (ha : 1 ≤ a) (hak : a ≤ k) (ht : mass (tail l) ≤ k+1) :
    Extra b a k l σ ≃ Extra b k k l σ where
  toFun x := ⟨⟨x.val.val, x.val.property.1.mono le_rfl hak,x.val.property.2⟩,x.property⟩
  invFun x := ⟨⟨x.val.val, ⟨x.val.property.1.1,by
    intro v hv
    have hh := (outer_units ht x).1
    rw [← hh] at hv
    rw [units_mem_one _ v hv]
    exact ⟨Nat.zero_lt_one,ha⟩⟩,x.val.property.2⟩,x.property⟩
  left_inv _ := rfl
  right_inv _ := rfl

theorem difference_truncation (ha : 1 ≤ a) (hak : a ≤ k) (hkb : k ≤ b)
    (ht : mass (tail l) ≤ k+1) :
    coeff b a l - coeff a b l = coeff k a l - coeff a k l := by
  rcases hkb.eq_or_lt with rfl | hkb
  · rfl
  have he : increment a b k l = increment b a k l := by
    unfold increment
    refine Finset.sum_congr rfl fun σ _ => ?_
    have e : Extra a b k l σ ≃ Extra b a k l σ :=
      (innerCut ha hak ht).trans ((boundaryEquiv (ha.trans hak) hkb ht σ).trans
        (outerCut ha hak ht).symm)
    rw [Nat.card_congr e]
  rw [cut_coeff b a k l, cut_coeff a b k l,min_eq_right hkb.le,min_eq_left hak,he]
  omega

end FixedRank

namespace FixedRank
variable {a b k d : ℕ} {l : Shape d}

private def rehead (h : ℕ) (l : Shape d) : Shape d := Fin.cons h (tail l)

private theorem rehead_shape (ha : 3 ≤ a) (hk : 2 ≤ k) (ht : mass (tail l) = k+1)
    (hl : Antitone l) :
    IsShape a k (rehead (a*k - mass (tail l)) l) := by
  have hlo : 2 * mass (tail l) ≤ a*k := by
    have hmul := Nat.mul_le_mul_right k ha
    omega
  constructor
  · intro i j hij
    cases i using Fin.cases with
    | zero =>
      cases j using Fin.cases with
      | zero => exact le_rfl
      | succ j =>
        simp only [rehead,Fin.cons_succ,Fin.cons_zero]
        have h := slot_le_mass (tail l) j
        omega
    | succ i =>
      cases j using Fin.cases with
      | zero => simp at hij
      | succ j =>
        simp only [rehead,Fin.cons_succ,tail]
        exact hl hij
  · rw [Fin.sum_univ_succ]
    simpa only [rehead,Fin.cons_zero,Fin.cons_succ,mass] using
      Nat.sub_add_cancel (show mass (tail l) ≤ a*k by omega)

private theorem rehead_coeff (a b h : ℕ) (l : Shape d) :
    coeff a b (rehead h l) = coeff a b l := by
  unfold coeff
  refine Finset.sum_congr rfl fun σ _ => ?_
  have he : Config a b (rehead h l) σ = Config a b l σ := by
    unfold Config Shift
    simp only [rehead,Fin.cons_succ,tail]
  rw [he]

/-- It suffices to test larger degrees strictly below the mass of the
tail. Replacing the larger degree also changes the required first part. -/
theorem compare_of_truncated (ha : 3 ≤ a) (hab : a ≤ b) (hl : IsShape a b l)
    (H : ∀ k : ℕ, a < k → ∀ m : Shape d, IsShape a k m → k < mass (tail m) →
      Compare a k m) : Compare a b l := by
  rcases hab.eq_or_lt with he | hab
  · rw [he]; exact le_rfl
  by_cases hs : mass (tail l) ≤ a+1
  · exact le_of_eq (first_boundary_coeff (by omega) hab.le hs)
  by_cases hb : b < mass (tail l)
  · exact H b hab l hl hb
  let k := mass (tail l) - 1
  have ht : mass (tail l) = k+1 := by unfold k; omega
  have hak : a < k := by omega
  have hm := rehead_shape ha (by omega : 2 ≤ k) ht hl.1
  have hc := H k hak _ hm (by
    have he : tail (rehead (a*k - mass (tail l)) l) = tail l := by
      funext i
      simp [tail,rehead]
    rw [he]; omega)
  have he := difference_truncation (by omega : 1 ≤ a) hak.le (by omega : k ≤ b) ht.le
  unfold Compare at hc ⊢
  rw [rehead_coeff,rehead_coeff] at hc
  omega

end FixedRank
