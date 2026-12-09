import ScaleWeyl.Grouped
import ScaleWeyl.Threshold
import MovingScale.Data
import WideEdge.Dense

/-! All third-row sizes above a linear lower bound, at bounded degree
ratios and with a quadratic second row. No restriction on the first gap. -/
namespace FixedRank.ScaleWeyl
open EdgeWall Finset
noncomputable section

theorem middle {c B : ℝ} (hB : 0 < B) (hc : 0 < c) :
    ∃ D u : ℝ, 0 < D ∧ 0 < u ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → (b:ℝ) ≤ B*a →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → D*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ u*(a:ℝ)^2 → Compare a b l := by
  obtain ⟨ε,K,u,he,hK,hu,hd⟩ := MovingScale.data hB hc
  have hk : 0 < ε/2 := by positivity
  obtain ⟨δ,T,hδ,hδ1,hT,M,hM⟩ := ordinary he hK hk
  let U := 1+8*T*K
  have hU : 0 < U := by unfold U; positivity
  obtain ⟨η,hη,_,R,hR⟩ := ScaleWeyl.grouped he hK hk (U^2)
  obtain ⟨D,hD,hN⟩ := hd (min δ η) 8 (lt_min hδ hη) ((min_le_left _ _).trans hδ1) (by norm_num)
  refine ⟨D,u,hD,hu,M+R+1,?_⟩
  intro a b ha hab hb l hl h1 h2 h3
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  rcases le_total (width l) (U*(a*Real.sqrt a)) with hclose | hwide
  · have hh := pow_le_pow_left₀ (zero_le_one.trans (width_ge l hl.1)) hclose 2
    rw [mul_pow,mul_pow,Real.sq_sqrt ha0.le,← pow_succ] at hh
    let m := ((l 0:ℝ)+l 1)/2
    let d : Fin 3 → ℝ := ![m,m,(l 2:ℝ)]
    have h01 : (l 1:ℝ) ≤ l 0 := by exact_mod_cast hl.1 (by decide : (0:Fin 3) ≤ 1)
    have h12 : (l 2:ℝ) ≤ l 1 := by exact_mod_cast hl.1 (by decide : (1:Fin 3) ≤ 2)
    have hm : (l 1:ℝ) ≤ m := by unfold m; linarith
    have hdm : (l 2:ℝ) ≤ m := h12.trans hm
    have hpos : 0 < (l 2:ℝ) := lt_of_lt_of_le (mul_pos hD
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
    obtain ⟨z,x,hz,hz2,hx0,_,hx,htie,hq,hJ,hzJ,hk',hsep,hcount,hi,hj,hmu,hcmp⟩ :=
      hN a b ha1 hab hb d ho hp hs (h1.trans hm) h2 h3
    apply (hcmp l hl swaps swaps_nonempty (swaps_fix (l:=d) rfl)).mpr
    exact hR a b (by omega) hab.le l hl.1 z x ⟨hz,hz2,hx0,hx,hq,hJ,hzJ,hk',hsep⟩
      ((htie 1 0 rfl).trans hx0) hh hcount hi hj (fun ψ => (hmu ψ).trans (min_le_right _ _))
  let d := fun i => (l i:ℝ)
  have hd : Antitone d := fun i j hij => Nat.cast_le.mpr (hl.1 hij)
  have hp (i : Fin 3) : 0 < d i :=
    ((mul_pos hD ha0).trans_le h2).trans_le (hd (Fin.le_last i))
  have hsum : (∑ i, d i) = (b:ℝ)*a := by
    unfold d
    rw [← Nat.cast_sum,hl.2,Nat.cast_mul,mul_comm]
  obtain ⟨z,x,hz,hz2,hx0,_,hx,_,hq,hJ,hzJ,hk',hsep,hb',hi,hj,hmu,hcmp⟩ :=
    hN a b ha1 hab hb d hd hp hsum h1 h2 h3
  have hgap := ScaleBox.gap ha1 hz hz2 (hx 1).1 (hx 1).2 (hx 2).1.le (hx 2).2 hk' hb' hi hj
  have hwidth : width l-1 = (a:ℝ)*b-d 2-2*d 1 := by
    rw [Fin.sum_univ_three] at hsum
    unfold d at hsum
    unfold width d
    linarith
  have hw := gap_scale (a:=(a:ℝ)) (q:=x 1) (T:=T) (L:=width l) (by exact_mod_cast ha1)
    hK (hwidth.le.trans hgap) hwide
  apply (hcmp l hl {1} (singleton_nonempty _) (by intro π hπ i; rw [mem_singleton.mp hπ]; rfl)).mpr
  exact hM a b (by omega) hab.le l z x ⟨hz,hz2,hx0,hx,hq,hJ,hzJ,hk',hsep⟩ hw hb' hi hj
    (fun ψ => (hmu ψ).trans (min_le_left _ _))

theorem dense {c B : ℝ} (hB : 0 < B) (hc : 0 < c) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ B*a →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → Compare a b l := by
  obtain ⟨D,u,hD,hu,N,hN⟩ := middle hB hc
  obtain ⟨M,hM⟩ := WideEdge.dense hB hc hD
  obtain ⟨R,hR⟩ := square hu
  refine ⟨N+M+R,?_⟩
  intro a b ha hab hb l hl h1 h2
  rcases hab.eq_or_lt with rfl | hab'
  · exact le_rfl
  rcases le_total (l 2:ℝ) (D*a) with h | h
  · exact hM a b (by omega) hab hb l hl h1 h2 h
  rcases le_total (l 2:ℝ) (u*(a:ℝ)^2) with h' | h'
  · exact hN a b (by omega) hab' hb l hl h1 h h'
  exact hR a b (by omega) hab l hl h'

theorem schur_dense {c B : ℝ} (hB : 0 < B) (hc : 0 < c) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ B*a →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → m l ≤ n l := by
  obtain ⟨N,hN⟩ := dense hB hc
  refine ⟨N,?_⟩
  intro a b ha hab hb S T m n hm hn l hl h1 h2
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab hb l hl h1 h2

end
end FixedRank.ScaleWeyl
