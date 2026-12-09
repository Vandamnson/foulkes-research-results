import FixedRank.WideReduction

/-! For each fixed tail it suffices to check the larger degree up to
the second part. Only the first part is changed by this reduction. -/
namespace FixedRank
namespace Sample
variable {d : ℕ}

def Frontier (x : Sample d) : Prop := x.Admissible ∧ x.b ≤ x.r

theorem lower_degree (x : Sample d) (hx : Failing Wide x) (ha : d+3 ≤ x.a) :
    ∃ y : Sample d, y.a = x.a ∧ Failing Frontier y := by
  by_cases hb : x.b ≤ x.r
  · exact ⟨x,rfl,⟨hx.1.1,hb⟩,hx.2⟩
  have hbr := (Nat.lt_of_not_ge hb).le
  have had := hx.1.1
  have har := hx.1.2
  have ht : Antitone (tail x.l) := fun _ _ hij => had.2.2.1.1 (Fin.succ_le_succ_iff.mpr hij)
  have hr : tail x.l 0 = x.r := rfl
  have hs : mass (tail x.l) ≤ (d+2)*x.r := by
    calc
      _ ≤ ∑ _i : Fin (d+2), x.r := Finset.sum_le_sum fun i _ => (ht (Fin.zero_le i)).trans hr.le
      _ = _ := by simp
  have hm := Nat.mul_le_mul_right x.r ha
  rw [Nat.succ_mul (d+2) x.r] at hm
  let m : Shape (d+2) := Fin.cons (x.a*x.r - mass (tail x.l)) (tail x.l)
  have hshape : IsShape x.a x.r m := by
    constructor
    · intro i j hij
      cases i using Fin.cases with
      | zero =>
        cases j using Fin.cases with
        | zero => exact le_rfl
        | succ j =>
          simp only [m,Fin.cons_succ,Fin.cons_zero]
          have h := ht (Fin.zero_le j)
          omega
      | succ i =>
        cases j using Fin.cases with
        | zero => simp at hij
        | succ j =>
          simp only [m,Fin.cons_succ]
          exact ht (Fin.succ_le_succ_iff.mp hij)
    · rw [Fin.sum_univ_succ]
      simp only [m,Fin.cons_zero,Fin.cons_succ]
      exact Nat.sub_add_cancel (by omega : mass (tail x.l) ≤ x.a*x.r)
  have he : tail m = tail x.l := by funext i; simp [tail,m]
  let y : Sample d := ⟨x.a,x.r,m⟩
  have hy : y.r = x.r := congrFun he 0
  have hy' : y.s = x.s := congrFun he 1
  refine ⟨y,rfl,⟨⟨had.1,har,hshape,?_,hy'.symm ▸ had.2.2.2.2⟩,hy.ge⟩,?_⟩
  · change x.r < mass (tail m)
    rw [he]
    exact lt_of_le_of_lt hbr had.2.2.2.1
  · intro hg
    have hc : coeff x.a x.r m ≤ coeff x.r x.a m :=
      (compare_iff_increment har.le m).mpr hg
    have hshape' : IsShape x.r x.a m := ⟨hshape.1,hshape.2.trans (Nat.mul_comm _ _)⟩
    have hout := hc.trans (outer_mono hshape' hbr)
    rw [coeff_eq_of_tail x.a x.r he,coeff_eq_of_tail x.b x.a he] at hout
    apply hx.2
    apply (compare_iff_increment had.2.1.le x.l).mp
    unfold Compare
    rw [coeff_cap x.a x.l ht hr.le hbr]
    exact hout

end Sample
open Sample

theorem fixedRank_iff_no_frontier_escape :
    FixedRankFoulkes ↔ ∀ d : ℕ, ¬ Escape (Failing (@Frontier d)) Sample.a r s := by
  rw [fixedRank_iff_no_wide_escape]
  apply forall_congr'
  intro d
  rw [← bounded_iff_no_escape, ← bounded_iff_no_escape]
  constructor
  · rintro ⟨N,hN⟩
    exact ⟨N,fun x hx h => hN x hx ⟨⟨h.1.1,h.1.1.2.1.trans_le h.1.2⟩,h.2⟩⟩
  · rintro ⟨N,hN⟩
    refine ⟨max N (d+3), fun x hx bad => ?_⟩
    obtain ⟨y,he,hy⟩ := x.lower_degree bad (le_of_max_le_right hx)
    exact hN y (he.symm ▸ le_of_max_le_left hx) hy

end FixedRank
