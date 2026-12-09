import EdgeOrdinary.Dense
import WideEdge.Ordinary
import EdgeTarget.Grouped
import WideEdge.Data

/-! Any fixed upper bound for the degree ratio is allowed, uniformly in all
three-row shapes in the stated range. -/
namespace FixedRank.WideEdge
open EdgeWall CompactEdge Finset
noncomputable section

theorem dense {c C B : ℝ} (hB : 0 < B) (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ B*a →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → Compare a b l := by
  obtain ⟨k,hk,P,hP⟩ := EdgeOrdinary.dense hc hC
  let κ := min k 1
  have hκ : 0 < κ := lt_min hk zero_lt_one
  have hκ1 : κ ≤ 1 := min_le_right _ _
  obtain ⟨ε,ρ,hε,hr,hr1,N,hN⟩ := data hB hc hC
  obtain ⟨T,hT,M,hM⟩ := ordinary hε hr.le hr1 hκ hκ1
  let U := 1+2*T/(1-ρ)^3
  have hr' := sub_pos.mpr hr1
  have hU : 0 < U := by unfold U; positivity
  obtain ⟨R,hR⟩ := EdgeTarget.grouped hε hr.le hr1 hκ hκ1 (U^2)
  refine ⟨N+M+R+P+1,?_⟩
  intro a b ha hab hb l hl h1 h2 h3
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  rcases le_total (b:ℝ) ((1+κ)*a) with hnear | hfar
  · exact hP a b (by omega) hab (hnear.trans (mul_le_mul_of_nonneg_right
      (add_le_add le_rfl (min_le_left k 1)) ha0.le)) l hl h1 h2 h3
  rcases le_total (width l) (U*(a*Real.sqrt a)) with hclose | hwide
  · have hh := pow_le_pow_left₀ (zero_le_one.trans (width_ge l hl.1)) hclose 2
    rw [mul_pow,mul_pow,Real.sq_sqrt ha0.le,← pow_succ] at hh
    let m := ((l 0:ℝ)+l 1)/2
    let d : Fin 3 → ℝ := ![m,m,(l 2:ℝ)]
    have h01 : (l 1:ℝ) ≤ l 0 := by exact_mod_cast hl.1 (by decide : (0:Fin 3) ≤ 1)
    have h12 : (l 2:ℝ) ≤ l 1 := by exact_mod_cast hl.1 (by decide : (1:Fin 3) ≤ 2)
    have hm : (l 1:ℝ) ≤ m := by unfold m; linarith
    have hdm : (l 2:ℝ) ≤ m := h12.trans hm
    have hpos : 0 < (l 2:ℝ) := lt_of_lt_of_le (mul_pos hc
      (Nat.cast_pos.mpr (by omega : 0 < a))) h2
    have ho : Antitone d := by
      intro i j hij
      fin_cases i <;> fin_cases j <;> first | exact le_rfl | exact hdm | exact False.elim (by revert hij; decide)
    have hp : ∀ i, 0 < d i := by
      intro i
      fin_cases i <;> first | exact hpos | exact hpos.trans_le hdm
    have hs : (∑ i, d i) = (b:ℝ)*a := by
      rw [Fin.sum_univ_three]
      change m + m + (l 2:ℝ) = _
      have he := hl.2
      rw [Fin.sum_univ_three] at he
      have he' : (l 0:ℝ)+l 1+l 2 = (a:ℝ)*b := by exact_mod_cast he
      unfold m
      linarith
    obtain ⟨z,x,hz,hzr,hx0,_,hx,htie,ht,hq,hzt,hcount,hi,hj⟩ :=
      hN a b (by omega) hab hb d ho hp hs (h1.trans hm) h2 h3
    exact hR a b (by omega) hfar l hl z x hz hzr hx0 ((htie 1 0 rfl).trans hx0)
      hx ht hq hzt hcount hi hj hh
  let d := fun i => (l i:ℝ)
  have hd : Antitone d := fun i j hij => Nat.cast_le.mpr (hl.1 hij)
  have hp (i : Fin 3) : 0 < d i :=
    ((mul_pos hc ha0).trans_le h2).trans_le (hd (Fin.le_last i))
  have hsum : (∑ i, d i) = (b:ℝ)*a := by
    unfold d
    rw [← Nat.cast_sum,hl.2,Nat.cast_mul,mul_comm]
  obtain ⟨z,x,hz,hzr,hx0,hxo,hx,_,ht,hq,hzt,hb',hi,hj⟩ :=
    hN a b (by omega) hab hb d hd hp hsum h1 h2 h3
  have hgap := EdgeWall.gap ha1 hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht hr1 hb' hi hj
  have hwidth : width l-1 = (a:ℝ)*b-d 2-2*d 1 := by
    rw [Fin.sum_univ_three] at hsum
    unfold d at hsum
    unfold width d
    linarith
  have hw := EdgeOrdinary.gap_scale (a:=(a:ℝ)) (q:=x 1) (T:=T) (L:=width l) (by exact_mod_cast ha1)
    hr1 (hwidth.le.trans hgap) hwide
  exact hM a b (by omega) hfar l hl z x hz hzr hx0 hx ht (hxo (by decide : (1:Fin 3) ≤ 2))
    hq hzt hw hb' hi hj

theorem schur_dense {c C B : ℝ} (hB : 0 < B) (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ B*a →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → m l ≤ n l := by
  obtain ⟨N,hN⟩ := dense hB hc hC
  refine ⟨N,?_⟩
  intro a b ha hab hb S T m n hm hn l hl h1 h2 h3
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab hb l hl h1 h2 h3

end
end FixedRank.WideEdge
