import EdgeOrdinary.Comparison
import RealBox.Comparison

/-! The near-diagonal three-row comparison with a dense second row and
a linear third row, without any restriction on the first row gap. -/
namespace FixedRank.EdgeOrdinary
open EdgeWall CompactEdge Shells Finset
noncomputable section

theorem dense {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ (1+κ)*a →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → Compare a b l := by
  obtain ⟨ε,ρ,κ,hε,hr,hr1,hκ,N,hN⟩ := comparison_data hc hC
  obtain ⟨T,hT,M,hM⟩ := comparison hε hr.le hr1 hκ
  let U := 1+2*T/(1-ρ)^3
  have hr' := sub_pos.mpr hr1
  have hU : 0 < U := by unfold U; positivity
  obtain ⟨k,hk,R,hR⟩ := RealBox.grouped_compare hc hC (U^2)
  refine ⟨min k (min κ 1),lt_min hk (lt_min hκ zero_lt_one),N+M+R+1,?_⟩
  intro a b ha hab hb l hl h1 h2 h3
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hba (u : ℝ) (hu : min k (min κ 1) ≤ u) : (b:ℝ) ≤ (1+u)*a :=
    hb.trans (mul_le_mul_of_nonneg_right (add_le_add le_rfl hu) ha0.le)
  rcases hab.eq_or_lt with rfl|hab
  · exact le_rfl
  rcases le_total (width l) (U*(a*Real.sqrt a)) with hclose | hwide
  · refine hR a b (by omega) hab.le (hba _ (min_le_left _ _)) l hl h1 h2 h3 ?_
    have hh := pow_le_pow_left₀ (zero_le_one.trans (width_ge l hl.1)) hclose 2
    rw [mul_pow,mul_pow,Real.sq_sqrt ha0.le,← pow_succ] at hh
    exact hh
  have hb2 : b ≤ 2*a := by
    have hh := hba 1 ((min_le_right _ _).trans (min_le_right _ _))
    norm_num at hh
    exact_mod_cast hh
  let d := fun i => (l i:ℝ)
  have hd : Antitone d := fun i j hij => Nat.cast_le.mpr (hl.1 hij)
  have hp (i : Fin 3) : 0 < d i :=
    ((mul_pos hc ha0).trans_le h2).trans_le (hd (Fin.le_last i))
  have hsum : (∑ i, d i) = (b:ℝ)*a := by
    unfold d
    rw [← Nat.cast_sum,hl.2,Nat.cast_mul,mul_comm]
  obtain ⟨z,x,hz,hzr,hx0,hxo,hx,_,ht,hq,hzt,hb',hi,hj,hsc,hmu,hcomp⟩ :=
    hN a b (by omega) hab (hba _ ((min_le_right _ _).trans (min_le_left _ _))) d hd hp hsum h1 h2 h3
  have hgap := EdgeWall.gap ha1 hz hzr (hx 1).1 (hx 1).2 (hx 2).1.le ht hr1 hb' hi hj
  have hwidth : width l-1 = (a:ℝ)*b-d 2-2*d 1 := by
    rw [Fin.sum_univ_three] at hsum
    unfold d at hsum
    unfold width d
    linarith
  have hw := gap_scale (a:=(a:ℝ)) (q:=x 1) (T:=T) (L:=width l) (by exact_mod_cast ha1)
    hr1 (hwidth.le.trans hgap) hwide
  have hmu' (ψ) : ‖multiplier a b z x ψ‖ ≤ 1 :=
    (hmu ψ).trans (Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr hκ.le) (Nat.cast_nonneg _)))
  have hs : ∀ π ∈ ({1} : Finset (Equiv.Perm (Fin 3))), ∀ i, d (π i) = d i := by
    intro π hπ i
    rw [mem_singleton.mp hπ]
    rfl
  exact (hcomp l hl {1} (singleton_nonempty _) hs).mpr
    (hM a b (by omega) hab hb2 l z x hz hzr hx0 hx ht (hxo (by decide : (1:Fin 3) ≤ 2))
      hq hzt hw hb' hi hj hsc hmu')

theorem schur_dense {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ κ : ℝ, 0 < κ ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b → (b:ℝ) ≤ (1+κ)*a →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → m l ≤ n l := by
  obtain ⟨κ,hκ,N,hN⟩ := dense hc hC
  refine ⟨κ,hκ,N,?_⟩
  intro a b ha hab hb S T m n hm hn l hl h1 h2 h3
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab hb l hl h1 h2 h3

end
end FixedRank.EdgeOrdinary
