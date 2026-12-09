import Layers.Formula

/-! If T ≤ 2a+1, at most one letter in a core of mass T can exceed a.
At a prescribed weight the residual core determines that letter. -/
namespace FixedRank.Layers
open Finset
noncomputable section
variable {d a b T : ℕ}

def weightTerm (μ y : Shape d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)),
    if ∀ i, (y i : ℤ) = shifted μ i + (σ i).val then (Equiv.Perm.sign σ : ℤ) else 0

def fullSum (g : ℕ) (μ : Shape d) : ℤ :=
  ∑ s : Core g (mass μ) (d+1), weightTerm μ s.val.sum

def belowTerm (μ y : Shape d) : ℤ :=
  ∑ σ : Equiv.Perm (Fin (d+1)),
    if ∀ i, (y i : ℤ) ≤ shifted μ i + (σ i).val then (Equiv.Perm.sign σ : ℤ) else 0

private theorem core_sum_small (hab : a ≤ b) (F : Multiset (Slot d) → ℤ) :
    (∑ s : Core a T d, F s.val) =
      ∑ s : Core b T d with ∀ v ∈ s.val, mass v ≤ a, F s.val := by
  classical
  let inc : Core a T d → Core b T d := fun s =>
    ⟨s.val, s.property.1, fun v hv =>
      ⟨(s.property.2 v hv).1, (s.property.2 v hv).2.trans hab⟩⟩
  refine sum_bij (fun s _ => inc s) ?_ ?_ ?_ (fun _ _ => rfl)
  · exact fun s _ => mem_filter.mpr ⟨mem_univ _, fun v hv => (s.property.2 v hv).2⟩
  · exact fun _ _ _ _ h => Subtype.ext (congrArg (fun x : Core b T d => x.val) h)
  · intro t ht
    have h := (mem_filter.mp ht).2
    exact ⟨⟨t.val,t.property.1,fun v hv => ⟨(t.property.2 v hv).1,h v hv⟩⟩,
      mem_univ _,rfl⟩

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

private theorem split_weight (ha : 1 ≤ a) (hab : a ≤ b) (ht : T ≤ 2*a+1)
    (p : Exponent d) (hp : ∑ i, p i = (T : ℤ)) (z : ℤ) :
    (∑ s : Core b T (d+1), if ∀ i, (s.val.sum i : ℤ) = p i then z else 0) -
    (∑ s : Core a T (d+1), if ∀ i, (s.val.sum i : ℤ) = p i then z else 0) =
    ∑ s : Core T T (d+1),
      if (a + mass s.val.sum < T ∧ T ≤ b + mass s.val.sum) ∧
        ∀ i, (s.val.sum i : ℤ) ≤ p i then z else 0 := by
  classical
  let F : Multiset (Shape d) → ℤ := fun s => if ∀ i, (s.sum i : ℤ) = p i then z else 0
  let smallEnough : Core b T (d+1) → Prop := fun s => ∀ v ∈ s.val, mass v ≤ a
  let eligible : Core T T (d+1) → Prop := fun s =>
    (a + mass s.val.sum < T ∧ T ≤ b + mass s.val.sum) ∧ ∀ i, (s.val.sum i : ℤ) ≤ p i
  let R := univ.filter eligible
  have hmass (s : Core T T (d+1)) (hs : s ∈ R) :
      mass (missing p s.val) + mass s.val.sum = T := by
    rw [← mass_cons]
    exact exact_total p hp _ (missing_eq p s.val (mem_filter.mp hs).2.2)
  have hsmall (s : Core T T (d+1)) (hs : s ∈ R) : mass s.val.sum ≤ a := by
    have := (mem_filter.mp hs).2.1.1
    omega
  have hbig (s : Core T T (d+1)) (hs : s ∈ R) :
      a < mass (missing p s.val) ∧ mass (missing p s.val) ≤ b := by
    have hm := hmass s hs
    obtain ⟨h₁,h₂⟩ := (mem_filter.mp hs).2.1
    omega
  let put (s : Core T T (d+1)) (hs : s ∈ R) : Core b T (d+1) :=
    ⟨missing p s.val ::ₘ s.val, by rw [mass_cons]; exact (hmass s hs).le, by
      intro v hv
      rcases Multiset.mem_cons.mp hv with hv | hv
      · subst v
        have hh := hbig s hs
        omega
      · exact ⟨(s.property.2 v hv).1,
          (member_mass_le hv).trans ((hsmall s hs).trans hab)⟩⟩
  have hget (s : Core T T (d+1)) (hs : s ∈ R) :
      (put s hs).val.filter (fun v => mass v ≤ a) = s.val := by
    change (missing p s.val ::ₘ s.val).filter (fun v => mass v ≤ a) = _
    rw [Multiset.filter_cons_of_neg (p := fun v : Shape d => mass v ≤ a) _ (hbig s hs).1.not_ge]
    exact Multiset.filter_eq_self.mpr fun _ hv => (member_mass_le hv).trans (hsmall s hs)
  change (∑ s : Core b T (d+1), F s.val) - (∑ s : Core a T (d+1), F s.val) = _
  rw [core_sum_small hab F, ← sum_filter_add_sum_filter_not univ smallEnough
    (fun s => F s.val), add_sub_cancel_left]
  symm
  rw [← sum_filter]
  change (∑ _s ∈ R, z) = ∑ s : Core b T (d+1) with ¬smallEnough s,
    if ∀ i, (s.val.sum i : ℤ) = p i then z else 0
  rw [← sum_filter]
  refine sum_bij put ?_ ?_ ?_ (fun _ _ => rfl)
  · intro s hs
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_univ _, ?_⟩,
      missing_eq p s.val (mem_filter.mp hs).2.2⟩
    exact fun h => (hbig s hs).1.not_ge (h _ (Multiset.mem_cons_self _ _))
  · intro s hs t ht' he
    apply Subtype.ext
    rw [← hget s hs, ← hget t ht', he]
  · intro t ht'
    obtain ⟨hm, he⟩ := mem_filter.mp ht'
    have hn : ¬ (∀ v ∈ t.val, mass v ≤ a) := (mem_filter.mp hm).2
    obtain ⟨v,hv,hva⟩ : ∃ v ∈ t.val, a < mass v := by
      by_contra hh
      exact hn fun v hv => Nat.le_of_not_gt (fun h => hh ⟨v,hv,h⟩)
    obtain ⟨r,hr⟩ := Multiset.exists_cons_of_mem hv
    have hvb := (t.property.2 v hv).2
    have htot := exact_total p hp _ he
    rw [hr,mass_cons] at htot
    let s : Core T T (d+1) := ⟨r,by omega,by
      intro w hw
      have hw' : w ∈ t.val := by rw [hr]; exact Multiset.mem_cons_of_mem hw
      have := member_mass_le hw
      exact ⟨(t.property.2 w hw').1,by omega⟩⟩
    have hh (i : Fin (d+1)) : (v i : ℤ) + (r.sum i : ℤ) = p i := by
      have hi := he i
      rwa [hr,Multiset.sum_cons,Pi.add_apply,Nat.cast_add] at hi
    have hs : s ∈ R := by
      refine mem_filter.mpr ⟨mem_univ _, ?_⟩
      change (a + mass r.sum < T ∧ T ≤ b + mass r.sum) ∧ ∀ i, (r.sum i : ℤ) ≤ p i
      exact ⟨by omega, fun i => by have := hh i; omega⟩
    refine ⟨s,hs,Subtype.ext ?_⟩
    have heq : missing p r = v := by
      funext i
      have := hh i
      unfold missing
      omega
    change missing p r ::ₘ r = t.val
    rw [heq,hr]

theorem fullSum_split (ha : 1 ≤ a) (hab : a ≤ b) (μ : Shape d) (ht : mass μ ≤ 2*a+1) :
    fullSum b μ - fullSum a μ =
      ∑ s : Core (mass μ) (mass μ) (d+1),
        if a + mass s.val.sum < mass μ ∧ mass μ ≤ b + mass s.val.sum
        then belowTerm μ s.val.sum else 0 := by
  unfold fullSum weightTerm belowTerm
  conv_lhs => lhs; rw [sum_comm]
  conv_lhs => rhs; rw [sum_comm]
  rw [← sum_sub_distrib]
  simp only [ite_sum_zero, ← ite_and]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun σ _ => ?_
  have hp : ∑ i, (shifted μ i + (σ i).val) = (mass μ : ℤ) := by
    rw [sum_add_distrib,Equiv.sum_comp σ (fun i => (i.val : ℤ))]
    simp only [shifted, sum_sub_distrib,mass,Nat.cast_sum]
    omega
  exact split_weight ha hab ht (fun i => shifted μ i + (σ i).val) hp
    (Equiv.Perm.sign σ : ℤ)

end
end FixedRank.Layers
