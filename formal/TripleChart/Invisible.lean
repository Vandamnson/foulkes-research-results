import TripleChart.PureTerm

namespace FixedRank.TripleChart
open Finset TripleCode Radial Radial.Words
open scoped Classical
noncomputable section
variable {ι : Type} [Fintype ι] {a b : ℕ} {p : Exponent 2}

theorem invisible (u : Pos ι ≃ Fin a) (hb : 0 < b) (f : HighGrid a b p)
    (hf : FreeLayer.view a b p f = 0) (x y : ι → ℂ) (t : ℂ) :
    oddSum (fun Y T => rowEval f.val.val.val (chart x Y T ∘ u.symm)) y t =
    oddSum (fun Y T => rowEval f.val.val.val (chart x Y T ∘ u.symm)) y 0 := by
  simp only [oddSum,rowEval,contract,mul_sum]
  conv_lhs => rw [sum_comm]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun w _ => ?_
  by_cases hw : pureRow b 2 ∈ pack w
  · obtain ⟨i,_,hi⟩ := Multiset.mem_map.mp hw
    have hr (j : Fin b) : w (u (u.symm i),j) = 0 := by
      rw [Equiv.apply_symm_apply]
      have hp : 0 < row w i (w (i,j)) := by
        unfold row hist
        exact Multiset.count_pos.mpr (Multiset.mem_map.mpr ⟨j,mem_univ_val _,rfl⟩)
      rw [hi,pureRow_apply] at hp
      by_contra hn
      simp [hn] at hp
    exact pure_term u hb w (u.symm i) hr (f.val.val.val w) x y t
  · simp [(FreeLayer.view_iff f).mp hf w hw]

end
end FixedRank.TripleChart
