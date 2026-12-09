import LongEdge.Radii
import LongEdge.Ratio
import LongEdge.Test
import LongEdge.Target
import WideEdge.Dense

/-! Fix the exponential savings and the truncation ratio before using the
ratio-dependent local integral estimate. The final degree has no upper bound. -/
namespace FixedRank.LongEdge
open CompactEdge Finset
noncomputable section

theorem dense {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → (l 1:ℝ) ≤ C*a^2 →
      c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → Compare a b l := by
  obtain ⟨L,ε,ρ,θ,hL,he,hr,hr1,hθ,hθ1,N,hN⟩ := uniform hc hC
  obtain ⟨γ,hγ,P,A,hA⟩ := ratio hr.le hr1 he hθ hθ1
  obtain ⟨J,hJ⟩ := exists_nat_gt (L+3*C+P+2)
  have hj : (2:ℝ) ≤ J := by linarith only [hJ,hL,hC,Nat.cast_nonneg (α:=ℝ) P]
  have hjp : P ≤ J := Nat.cast_le (α:=ℝ) |>.mp (by linarith only [hJ,hL,hC])
  have hjc : 3*C ≤ (J:ℝ) := by linarith only [hJ,hL,Nat.cast_nonneg (α:=ℝ) P]
  have hjl : L ≤ (J:ℝ) := by linarith only [hJ,hC,Nat.cast_nonneg (α:=ℝ) P]
  have hj0 : 0 < (J:ℝ) := by linarith only [hj]
  obtain ⟨ε',ρ',he',hr',hr1',D,hD⟩ := WideEdge.data hj0 hc hC
  obtain ⟨T,hT,M,hM⟩ := target he' hr'.le hr1' hγ
  obtain ⟨G,hG⟩ := large_gap hT hθ1
  obtain ⟨B,hB⟩ := WideEdge.dense hj0 hc hC
  refine ⟨N+A+D+M+G+B+1,?_⟩
  intro a b ha hab l hl hrlo hrhi hslo hshi
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have heq : ((J*a:ℕ):ℝ) = (J:ℝ)*a := Nat.cast_mul _ _
  rcases le_total b (J*a) with hb | hb
  · exact hB a b (by omega) hab ((Nat.cast_le.mpr hb).trans_eq heq) l hl hrlo hslo hshi
  have hm : a ≤ J*a := Nat.le_mul_of_pos_left _ (Nat.cast_pos.mp hj0)
  have hsize : 2*l 1 + l 2 ≤ J*a*a := by
    have hsq : (a:ℝ) ≤ (a:ℝ)^2 := by
      rw [sq]
      exact le_mul_of_one_le_right ha0.le (Nat.one_le_cast.mpr ha1)
    have h : 2*(l 1:ℝ)+l 2 ≤ (J:ℝ)*a*a := by
      linarith only [hrhi,hshi,mul_le_mul_of_nonneg_left hsq hC.le,
        mul_le_mul_of_nonneg_right hjc (sq_nonneg (a:ℝ))]
    exact_mod_cast h
  obtain ⟨μ,hu,_,h1,h2,hmono⟩ := extend_target hb l hl hsize
  rw [← h1] at hrlo hrhi
  rw [← h2] at hslo hshi
  let d := fun i => (μ i:ℝ)
  have hd : Antitone d := fun i j hij => Nat.cast_le.mpr (hu.1 hij)
  have hp (i : Fin 3) : 0 < d i :=
    ((mul_pos hc ha0).trans_le hslo).trans_le (hd (Fin.le_last i))
  have hsum : (∑ i, d i) = ((J*a:ℕ):ℝ)*a := by
    unfold d
    rw [← Nat.cast_sum,hu.2,Nat.cast_mul]
  obtain ⟨z,x,hz,hzr,hx0,hxo,hx,_,ht,hq,hzt,hcount,hi,hj'⟩ :=
    hD a (J*a) (by omega) hm heq.le d hd hp hsum hrlo hslo hshi
  have hz1 := hzr.trans_lt hr1'
  have hlower : L*a ≤ ((J*a:ℕ):ℝ) :=
    (mul_le_mul_of_nonneg_right hjl ha0.le).trans_eq heq.symm
  obtain ⟨hq',hzt',ht',hrat,hpow⟩ := hN a (by omega) z (x 1) (x 2) hz hz1
    (hx 1).1 (hx 1).2 (hx 2).1 (hx 2).2 (hlower.trans_eq hcount.symm)
    (hrlo.trans_eq hi.symm) (hi.le.trans hrhi) (hslo.trans_eq hj'.symm) (hj'.le.trans hshi)
  have hm2 : (1+1)*(a:ℝ) ≤ ((J*a:ℕ):ℝ) :=
    (mul_le_mul_of_nonneg_right (by linarith only [hj] : (1:ℝ)+1 ≤ J) ha0.le).trans_eq heq.symm
  obtain ⟨w,hw,hw1,hsave⟩ := hA a b J (by omega) hjp hm2 hb z x hz hz1 hx hx0
    ht' hq' hzt' hrat hpow
  apply criterion hl hu h1 h2 hmono hz hz1 hw hw1 hx hx0 (Real.exp_pos _).le hsave
  exact hM a (J*a) (by omega) μ z x hz hzr hx0 hx ht (hxo (by decide : (1:Fin 3) ≤ 2))
    hq hzt (hG a (by omega) (x 1) (hx 1).1 hpow) hcount hi hj'

theorem schur_dense {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → (l 1:ℝ) ≤ C*a^2 →
      c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → m l ≤ n l := by
  obtain ⟨N,hN⟩ := dense hc hC
  refine ⟨N,?_⟩
  intro a b ha hab S T m n hm hn l hl h1 h2 h3 h4
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab l hl h1 h2 h3 h4

end
end FixedRank.LongEdge
