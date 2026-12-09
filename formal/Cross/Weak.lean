import Cross.First

/-! A missing tail at a tied first row has adjacent entries h and h+1
after reattachment. Its contribution vanishes by the stated hypothesis. -/
namespace FixedRank.Cross
open Thin Finset

variable {d : ℕ}

private theorem weak_tail (h : ℕ) (u : Shape d) :
    tail (Fin.cons h u : Shape (d+1)) = u := by
  funext i
  simp [tail]

private theorem weak_head (l : Shape (d+1)) (hl : Antitone l) (h : ℕ)
    (hhi : h ≤ l 0) (hnear : l 0 ≤ h+1) (G : Shape (d+1) → ℤ)
    (hz : ∀ t : Shape (d+1), t 0 + 1 = t 1 → G t = 0) :
    (∑ t ∈ (below l).filter (Vertical l) with t 0 = h, G t) =
      ∑ u ∈ (below (tail l)).filter (Vertical (tail l)), G (Fin.cons h u) := by
  symm
  refine sum_bij_ne_zero (fun u _ _ => (Fin.cons h u : Shape (d+1)))
    ?_ ?_ ?_ (fun _ _ _ => rfl)
  · intro u hu hne
    obtain ⟨hu,hv⟩ := mem_filter.mp hu
    have ha := ((mem_below _ _).mp hu).1
    have hlo : u 0 ≤ h := by
      have hu₀ : u 0 ≤ l 0 := (hv 0).1.trans (hl (Fin.zero_le (0 : Fin (d+1)).succ))
      by_contra hbad
      apply hne
      apply hz
      rw [Fin.cons_zero, ← Fin.succ_zero_eq_one, Fin.cons_succ]
      omega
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
          exact (ha (Fin.zero_le j)).trans hlo
      | succ i =>
        cases j using Fin.cases with
        | zero => exact (Nat.not_succ_le_zero i.val hij).elim
        | succ j =>
          rw [Fin.cons_succ,Fin.cons_succ]
          exact ha (Fin.succ_le_succ_iff.mp hij)
    exact mem_filter.mpr ⟨mem_filter.mpr ⟨(mem_below _ _).mpr
      ⟨ha',fun i => (hv' i).1⟩,hv'⟩,by simp⟩
  · intro u _ _ v _ _ he
    exact (weak_tail h u).symm.trans ((congrArg tail he).trans (weak_tail h v))
  · intro t ht hne
    obtain ⟨ht,he⟩ := mem_filter.mp ht
    obtain ⟨ht,hv⟩ := mem_filter.mp ht
    have ha := ((mem_below _ _).mp ht).1
    have htail : Vertical (tail l) (tail t) := fun i => hv i.succ
    have hanti : Antitone (tail t) :=
      fun _ _ hij => ha (Fin.succ_le_succ_iff.mpr hij)
    have heq : (Fin.cons h (tail t) : Shape (d+1)) = t := by
      funext i
      cases i using Fin.cases with
      | zero => rw [Fin.cons_zero]; exact he.symm
      | succ i => simp only [Fin.cons_succ,tail]
    exact ⟨tail t,mem_filter.mpr ⟨(mem_below _ _).mpr
      ⟨hanti,fun i => (htail i).1⟩,htail⟩,by rw [heq]; exact hne,heq⟩

theorem split_weak (l : Shape (d+1)) (hl : Antitone l) (hpos : 1 ≤ l 0)
    (F : Shape (d+1) → ℤ) (hz : ∀ t : Shape (d+1), t 0 + 1 = t 1 → F t = 0) :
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
  let G : Shape (d+1) → ℤ := fun t => (-1 : ℤ)^(mass l - mass t) * F t
  have hg : ∀ t : Shape (d+1), t 0 + 1 = t 1 → G t = 0 := by
    intro t ht
    simp only [G, hz t ht, mul_zero]
  rw [← sum_filter,← sum_filter,
    ← sum_filter_add_sum_filter_not ((below l).filter (Vertical l)) (fun t => t 0 = l 0),
    he, weak_head l hl (l 0) le_rfl (Nat.le_succ _) G hg,
    weak_head l hl (l 0 - 1) (by omega) (by omega) G hg, ← sum_add_distrib]
  refine sum_congr rfl fun u hu => ?_
  have hle : mass u ≤ mass (tail l) := mass_le_of_vertical_kernel (mem_filter.mp hu).2
  have hm := mass_tail l
  have hcons (h : ℕ) : mass (Fin.cons h u : Shape (d+1)) = h + mass u := by
    rw [mass_tail,Fin.cons_zero,weak_tail]
  have h₀ : mass l - mass (Fin.cons (l 0) u : Shape (d+1)) = mass (tail l) - mass u := by
    rw [hcons]
    omega
  have h₁ : mass l - mass (Fin.cons (l 0 - 1) u : Shape (d+1)) =
      mass (tail l) - mass u + 1 := by
    rw [hcons]
    omega
  dsimp only [G]
  rw [h₀,h₁,pow_succ]
  ring

end FixedRank.Cross
