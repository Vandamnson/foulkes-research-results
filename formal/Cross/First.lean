import Thin.Ideal

/-! With a strict gap at the top, either possible first row of a
vertical removal can be placed over every admissible tail. The two
choices have opposite signs. -/
namespace FixedRank.Cross
open Thin Finset

variable {d : ℕ}

private theorem tail_join (h : ℕ) (u : Shape d) :
    tail (Fin.cons h u : Shape (d+1)) = u := by
  funext i
  simp [tail]

private theorem mass_join (h : ℕ) (u : Shape d) :
    mass (Fin.cons h u : Shape (d+1)) = h + mass u := by
  rw [mass_tail,Fin.cons_zero,tail_join]

private theorem sum_at_head (l : Shape (d+1)) (hl : Antitone l) (h : ℕ)
    (hlo : l 1 ≤ h) (hhi : h ≤ l 0) (hnear : l 0 ≤ h+1) (G : Shape (d+1) → ℤ) :
    (∑ t ∈ (below l).filter (Vertical l) with t 0 = h, G t) =
      ∑ u ∈ (below (tail l)).filter (Vertical (tail l)), G (Fin.cons h u) := by
  symm
  refine sum_bij (fun u _ => (Fin.cons h u : Shape (d+1))) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro u hu
    obtain ⟨hu,hv⟩ := mem_filter.mp hu
    have ha := ((mem_below _ _).mp hu).1
    have hv' : Vertical l (Fin.cons h u) := by
      intro i
      cases i using Fin.cases with
      | zero => rw [Fin.cons_zero]; exact ⟨hhi,hnear⟩
      | succ i => rw [Fin.cons_succ]; exact hv i
    have ha' : Antitone (Fin.cons h u : Shape (d+1)) := by
      intro i j hij
      cases i using Fin.cases with
      | zero =>
        cases j using Fin.cases with
        | zero => exact le_rfl
        | succ j =>
          rw [Fin.cons_succ,Fin.cons_zero]
          have hj : (1 : Fin (d+2)) ≤ j.succ := by
            rw [← Fin.succ_zero_eq_one]
            exact Fin.succ_le_succ_iff.mpr (Fin.zero_le _)
          exact (hv j).1.trans ((hl hj).trans hlo)
      | succ i =>
        cases j using Fin.cases with
        | zero => exact (Nat.not_succ_le_zero i.val hij).elim
        | succ j =>
          rw [Fin.cons_succ,Fin.cons_succ]
          exact ha (Fin.succ_le_succ_iff.mp hij)
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨(mem_below _ _).mpr
      ⟨ha',fun i => (hv' i).1⟩,hv'⟩,by simp⟩
  · intro u _ v _ he
    exact (tail_join h u).symm.trans ((congrArg tail he).trans (tail_join h v))
  · intro t ht
    obtain ⟨ht,he⟩ := mem_filter.mp ht
    obtain ⟨ht,hv⟩ := mem_filter.mp ht
    have ha := ((mem_below _ _).mp ht).1
    have htail : Vertical (tail l) (tail t) := fun i => hv i.succ
    have hanti : Antitone (tail t) :=
      fun _ _ hij => ha (Fin.succ_le_succ_iff.mpr hij)
    refine ⟨tail t,mem_filter.mpr ⟨(mem_below _ _).mpr
      ⟨hanti,fun i => (htail i).1⟩,htail⟩,?_⟩
    funext i
    cases i using Fin.cases with
    | zero => rw [Fin.cons_zero]; exact he.symm
    | succ i => simp only [Fin.cons_succ,tail]

theorem split_first (l : Shape (d+1)) (hl : Antitone l) (hgap : l 1 < l 0)
    (F : Shape (d+1) → ℤ) :
    (∑ t ∈ below l, if Vertical l t then (-1 : ℤ)^(mass l - mass t) * F t else 0) =
      ∑ u ∈ below (tail l), if Vertical (tail l) u then
        (-1 : ℤ)^(mass (tail l) - mass u) *
          (F (Fin.cons (l 0) u) - F (Fin.cons (l 0 - 1) u)) else 0 := by
  have he : ((below l).filter (Vertical l)).filter (fun t => ¬t 0 = l 0) =
      ((below l).filter (Vertical l)).filter (fun t => t 0 = l 0 - 1) := by
    ext t
    simp only [mem_filter]
    refine and_congr_right fun ht => ?_
    have := ht.2 0
    omega
  rw [← sum_filter,← sum_filter,
    ← sum_filter_add_sum_filter_not ((below l).filter (Vertical l)) (fun t => t 0 = l 0),
    he,sum_at_head l hl (l 0) hgap.le le_rfl (Nat.le_succ _),
    sum_at_head l hl (l 0 - 1) (by omega) (by omega) (by omega),← sum_add_distrib]
  refine sum_congr rfl fun u hu => ?_
  have hle : mass u ≤ mass (tail l) := mass_le_of_vertical_kernel (mem_filter.mp hu).2
  have hm := mass_tail l
  have h₀ : mass l - mass (Fin.cons (l 0) u : Shape (d+1)) = mass (tail l) - mass u := by
    rw [mass_join]
    omega
  have h₁ : mass l - mass (Fin.cons (l 0 - 1) u : Shape (d+1)) =
      mass (tail l) - mass u + 1 := by
    rw [mass_join]
    omega
  rw [h₀,h₁,pow_succ]
  ring

end FixedRank.Cross
