import Layers.Oversize

/-! Mark one distinct oversize row. Erasing it and remembering the
prescribed Weyl weight determines the entire marked core, even when
the same row occurs repeatedly or other oversize rows are present. -/
namespace FixedRank.Errors
open Finset Layers
noncomputable section
variable {d a b T : ℕ}

def over (a : ℕ) (s : Multiset (Slot d)) : Finset (Slot d) :=
  s.toFinset.filter fun v => a < mass v

theorem mem_over {s : Multiset (Slot d)} {v : Slot d} :
    v ∈ over a s ↔ v ∈ s ∧ a < mass v := by
  simp only [over, mem_filter, Multiset.mem_toFinset]

private abbrev Mark (d T : ℕ) := Σ _ : Core (2*T) (2*T) (d+1), Shape d

private def marked (a b d T : ℕ) : Finset (Mark d T) :=
  univ.sigma fun s : Core (2*T) (2*T) (d+1) => over a s.val \ over b s.val

private theorem mem_marked {x : Mark d T} :
    x ∈ marked a b d T ↔ x.2 ∈ x.1.val ∧ a < mass x.2 ∧ mass x.2 ≤ b := by
  simp only [marked, mem_sigma, mem_univ, true_and, mem_sdiff, mem_over]
  constructor
  · rintro ⟨⟨hv, ha⟩, hn⟩
    exact ⟨hv, ha, le_of_not_gt fun h => hn ⟨hv, h⟩⟩
  · rintro ⟨hv, ha, hb⟩
    exact ⟨⟨hv, ha⟩, fun h => hb.not_gt h.2⟩

private theorem sum_marked (hab : a ≤ b) (T : ℕ) (F : Shape d → ℤ) :
    (∑ s : Core (2*T) (2*T) (d+1),
        (((over a s.val).card : ℤ) - ((over b s.val).card : ℤ)) * F s.val.sum) =
      ∑ x ∈ marked a b d T, F x.1.val.sum := by
  rw [marked, sum_sigma]
  refine sum_congr rfl fun s _ => ?_
  have h : over b s.val ⊆ over a s.val := by
    intro v hv
    obtain ⟨hv, hm⟩ := mem_over.mp hv
    exact mem_over.mpr ⟨hv, hab.trans_lt hm⟩
  have he : ((over a s.val).card : ℤ) - ((over b s.val).card : ℤ) =
      ((over a s.val \ over b s.val).card : ℤ) := by
    have := card_sdiff_add_card_eq_card h
    omega
  rw [he, ← nsmul_eq_mul]
  exact (sum_const _).symm

private def missing (p : Exponent d) (s : Multiset (Shape d)) : Shape d :=
  fun i => (p i - s.sum i).toNat

private theorem exact_total (p : Exponent d) (hp : ∑ i, p i = (T : ℤ)) (y : Shape d)
    (hy : ∀ i, (y i : ℤ) = p i) : mass y = T := by
  have he := sum_congr (s₁ := univ) rfl (fun i _ => hy i)
  rw [← Nat.cast_sum, hp] at he
  exact Int.ofNat_inj.mp he

private theorem missing_eq (p : Exponent d) (s : Multiset (Shape d))
    (hle : ∀ i, (s.sum i : ℤ) ≤ p i) :
    ∀ i, (((missing p s ::ₘ s).sum i) : ℤ) = p i := by
  intro i
  rw [Multiset.sum_cons, Pi.add_apply, Nat.cast_add]
  exact (congrArg (fun x : ℤ => x + (s.sum i : ℤ))
    (Int.toNat_of_nonneg (sub_nonneg.mpr (hle i)))).trans (sub_add_cancel _ _)

private theorem distinct_weight (ha : 1 ≤ a) (b : ℕ)
    (p : Exponent d) (hp : ∑ i, p i = (T : ℤ)) (z : ℤ) :
    (∑ x ∈ marked a b d T, if ∀ i, (x.1.val.sum i : ℤ) = p i then z else 0) =
      ∑ s : Core T T (d+1),
        if (a + mass s.val.sum < T ∧ T ≤ b + mass s.val.sum) ∧
          ∀ i, (s.val.sum i : ℤ) ≤ p i then z else 0 := by
  classical
  let R := univ.filter fun s : Core T T (d+1) =>
    (a + mass s.val.sum < T ∧ T ≤ b + mass s.val.sum) ∧ ∀ i, (s.val.sum i : ℤ) ≤ p i
  have hmass (s : Core T T (d+1)) (hs : s ∈ R) :
      mass (missing p s.val) + mass s.val.sum = T := by
    rw [← mass_cons]
    exact exact_total p hp _ (missing_eq p s.val (mem_filter.mp hs).2.2)
  have hbig (s : Core T T (d+1)) (hs : s ∈ R) :
      a < mass (missing p s.val) ∧ mass (missing p s.val) ≤ b := by
    have hm := hmass s hs
    obtain ⟨h₁,h₂⟩ := (mem_filter.mp hs).2.1
    omega
  let put (s : Core T T (d+1)) (hs : s ∈ R) : Mark d T :=
    ⟨⟨missing p s.val ::ₘ s.val, by rw [mass_cons, hmass s hs]; omega, by
      intro v hv
      rcases Multiset.mem_cons.mp hv with hv | hv
      · subst v
        have hb := hbig s hs
        have ht := hmass s hs
        omega
      · have := s.property.2 v hv
        omega⟩, missing p s.val⟩
  symm
  rw [← sum_filter, ← sum_filter]
  refine sum_bij put ?_ ?_ ?_ (fun _ _ => rfl)
  · intro s hs
    exact mem_filter.mpr ⟨mem_marked.mpr ⟨Multiset.mem_cons_self _ _, hbig s hs⟩,
      missing_eq p s.val (mem_filter.mp hs).2.2⟩
  · intro s hs t ht he
    have h1 : missing p s.val ::ₘ s.val = missing p t.val ::ₘ t.val :=
      congrArg (fun x : Mark d T => x.1.val) he
    have h2 : missing p s.val = missing p t.val := congrArg (fun x : Mark d T => x.2) he
    rw [h2, Multiset.cons_inj_right] at h1
    exact Subtype.ext h1
  · intro x hx
    obtain ⟨hm, he⟩ := mem_filter.mp hx
    obtain ⟨hv, hva, hvb⟩ := mem_marked.mp hm
    obtain ⟨r, hr⟩ := Multiset.exists_cons_of_mem hv
    have htot := exact_total p hp _ he
    rw [hr, mass_cons] at htot
    let s : Core T T (d+1) := ⟨r, by omega, by
      intro w hw
      have hw' : w ∈ x.1.val := by rw [hr]; exact Multiset.mem_cons_of_mem hw
      have := member_mass_le hw
      exact ⟨(x.1.property.2 w hw').1, by omega⟩⟩
    have hh (i : Fin (d+1)) : (x.2 i : ℤ) + (r.sum i : ℤ) = p i := by
      have hi := he i
      rwa [hr, Multiset.sum_cons, Pi.add_apply, Nat.cast_add] at hi
    have hs : s ∈ R := by
      refine mem_filter.mpr ⟨mem_univ _, ?_⟩
      change (a + mass r.sum < T ∧ T ≤ b + mass r.sum) ∧ ∀ i, (r.sum i : ℤ) ≤ p i
      exact ⟨by omega, fun i => by have := hh i; omega⟩
    have heq : missing p r = x.2 := by
      funext i
      have := hh i
      unfold missing
      omega
    refine ⟨s, hs, Sigma.ext (Subtype.ext ?_) (heq_of_eq heq)⟩
    change missing p r ::ₘ r = x.1.val
    rw [heq, hr]

theorem over_split (ha : 1 ≤ a) (hab : a ≤ b) (μ : Shape d) :
    (∑ s : Core (2*mass μ) (2*mass μ) (d+1),
      (((over a s.val).card : ℤ) - ((over b s.val).card : ℤ)) * weightTerm μ s.val.sum) =
      ∑ s : Core (mass μ) (mass μ) (d+1),
        if a + mass s.val.sum < mass μ ∧ mass μ ≤ b + mass s.val.sum
        then belowTerm μ s.val.sum else 0 := by
  rw [sum_marked hab (mass μ) (weightTerm μ)]
  unfold weightTerm belowTerm
  conv_lhs => rw [sum_comm]
  simp only [ite_sum_zero, ← ite_and]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun σ _ => ?_
  have hp : ∑ i, (shifted μ i + (σ i).val) = (mass μ : ℤ) := by
    rw [sum_add_distrib, Equiv.sum_comp σ (fun i => (i.val : ℤ))]
    simp only [shifted, sum_sub_distrib, mass, Nat.cast_sum]
    omega
  exact distinct_weight ha b (fun i => shifted μ i + (σ i).val) hp (Equiv.Perm.sign σ : ℤ)

private theorem oversize_point (μ y : Shape (d+1)) (hl : Antitone μ)
    (hu : tail μ 0 ≤ a+1) :
    (if a + mass y < mass μ ∧ mass μ ≤ b + mass y then belowTerm μ y else 0) =
      ∑ j ∈ Ioc a b, if y 0 + j = μ 0 then weightTerm (tail μ) (tail y) else 0 := by
  have hy := mass_tail y
  have hm := mass_tail μ
  by_cases hw : a + mass y < mass μ ∧ mass μ ≤ b + mass y
  · rw [ite_eq_left hw, belowTerm_long μ y hl (by omega)]
    by_cases hz : weightTerm (tail μ) (tail y) = 0
    · simp [hz]
    have he := weightTerm_mass _ _ hz
    have hj : μ 0 - y 0 ∈ Ioc a b := mem_Ioc.mpr (by omega)
    rw [sum_eq_single_of_mem (μ 0 - y 0) hj, ite_eq_left (show y 0 + (μ 0 - y 0) = μ 0 by omega)]
    intro j _ hj'
    exact ite_eq_right (by omega)
  · rw [ite_eq_right hw]
    symm
    refine sum_eq_zero fun j hj => ?_
    obtain ⟨ha,hb⟩ := mem_Ioc.mp hj
    by_cases he : y 0 + j = μ 0
    · rw [ite_eq_left he]
      by_contra hn
      have := weightTerm_mass _ _ hn
      omega
    · exact ite_eq_right he

/-- Each row of size in (a,b] contributes once per distinct value.
There is no restriction on the total size of the diagram. -/
theorem over_diff (ha : 1 ≤ a) (hab : a ≤ b) (μ : Shape (d+1)) (hl : Antitone μ)
    (hu : tail μ 0 ≤ a) :
    (∑ s : Core (2*mass μ) (2*mass μ) (d+2),
      (((over a s.val).card : ℤ) - ((over b s.val).card : ℤ)) * weightTerm μ s.val.sum) =
      ∑ j ∈ Ioc a b, oversizeLayer j μ := by
  rw [over_split ha hab μ]
  unfold oversizeLayer
  conv_rhs => rw [sum_comm]
  exact sum_congr rfl fun s _ => oversize_point μ s.val.sum hl (by omega)

end
end FixedRank.Errors
