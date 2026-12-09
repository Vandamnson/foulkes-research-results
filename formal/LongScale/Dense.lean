import LongEdge.Dense
import LongScale.Source
import LongScale.Gap
import LongScale.Target
import ScaleWeyl.Dense

/-! No ratio bound and no upper bound on the last row other than ordering. -/
namespace FixedRank.LongScale
open CompactEdge Finset ScaleWeyl _root_.FixedRank.Tilt Conditioned
noncomputable section

theorem dense {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → (l 1:ℝ) ≤ C*a^2 →
      c*(a:ℝ) ≤ l 2 → Compare a b l := by
  obtain ⟨J,hJ⟩ := exists_nat_gt (3*C+2)
  have hj : (2:ℝ) ≤ J := by linarith only [hJ,hC]
  have hj0 : 0 < (J:ℝ) := by linarith only [hj]
  obtain ⟨ε,K,u,he,hK,hu,hd⟩ := MovingScale.data hj0 hc
  let κ := ε/2
  let δ := 1/(8*K)
  have hk : 0 < κ := by unfold κ; positivity
  have hδ : 0 < δ := by unfold δ; positivity
  let E := 2*K/(δ*κ)
  let L := max 8 (K/Real.exp (-(E+1)))
  have hL : 0 < L := lt_of_lt_of_le (by norm_num : (0:ℝ) < 8) (le_max_left _ _)
  obtain ⟨D,hD,hN⟩ := hd 1 L zero_lt_one le_rfl hL
  obtain ⟨M,hM⟩ := target hδ he hK hk
  obtain ⟨B,hB⟩ := ScaleWeyl.dense hj0 hc
  obtain ⟨R,hR⟩ := ScaleWeyl.square hu
  obtain ⟨P,hP⟩ := LongEdge.dense hc (hC.trans_le (le_max_left C D))
  refine ⟨M+B+R+P+1,?_⟩
  intro a b ha hab l hl hrlo hrhi hslo
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  rcases le_total (l 2:ℝ) (D*a) with h | h
  · exact hP a b (by omega) hab l hl hrlo
      (hrhi.trans (mul_le_mul_of_nonneg_right (le_max_left C D) (sq_nonneg _))) hslo
      (h.trans (mul_le_mul_of_nonneg_right (le_max_right C D) ha0.le))
  rcases le_total (u*(a:ℝ)^2) (l 2:ℝ) with hs | hs
  · exact hR a b (by omega) hab l hl hs
  have heq : ((J*a:ℕ):ℝ) = (J:ℝ)*a := Nat.cast_mul _ _
  rcases le_total b (J*a) with hb | hb
  · exact hB a b (by omega) hab ((Nat.cast_le.mpr hb).trans_eq heq) l hl hrlo hslo
  have hm2 : 2*a ≤ J*a := Nat.mul_le_mul_right _ (by exact_mod_cast hj)
  have hm : a < J*a := by omega
  have h21 : (l 2:ℝ) ≤ l 1 := Nat.cast_le.mpr (hl.1 (by decide : (1:Fin 3) ≤ 2))
  have hgap : (a:ℝ)^2 ≤ (a:ℝ)*(↑(J*a:ℕ)) - l 2 - 2*l 1 := by
    rw [heq]
    linarith only [hrhi,h21,sq_nonneg (a:ℝ),
      mul_le_mul_of_nonneg_right hJ.le (sq_nonneg (a:ℝ))]
  have hsize : 2*l 1 + l 2 ≤ J*a*a := by
    have h' : 2*(l 1:ℝ)+l 2 ≤ ((J*a:ℕ):ℝ)*a := by
      linarith only [hgap,sq_nonneg (a:ℝ)]
    exact_mod_cast h'
  obtain ⟨μ,hu,_,h1,h2,hmono⟩ := LongEdge.extend_target hb l hl hsize
  rw [← h1] at hrlo hgap
  rw [← h2] at hslo h hs hgap
  let d := fun i => (μ i:ℝ)
  have hd : Antitone d := fun i j hij => Nat.cast_le.mpr (hu.1 hij)
  have hp (i : Fin 3) : 0 < d i :=
    ((mul_pos hc ha0).trans_le hslo).trans_le (hd (Fin.le_last i))
  have hsum : (∑ i, d i) = ((J*a:ℕ):ℝ)*a := by
    unfold d
    rw [← Nat.cast_sum,hu.2,Nat.cast_mul]
  obtain ⟨z,x,hz,hz2,hx0,_,hx,_,hq,hwidth,hzJ,hk',hsep,hcount,hi,hj',_,_⟩ :=
    hN a (J*a) ha1 hm heq.le d hd hp hsum hrlo h hs
  have hj8 : 8 ≤ br (x 2) (a+1) := (le_max_left _ _).trans hwidth
  have H : Control a ε K κ z x := ⟨hz,hz2,hx0,hx,hq,hj8,hzJ,hk',hsep⟩
  have hg : δ ≤ (1-x 1)*a := slope H ha1 hK hcount hi hj' hgap
  have hz1 : z < 1 := hz2.trans_lt (by norm_num)
  have hsmall : z ≤ Real.exp (-(E+1)) := narrow
    (lt_of_lt_of_le (by norm_num : (0:ℝ) < 8) hj8) hk' ((le_max_right _ _).trans hwidth)
  have hpre : prefactor a z x ≤ 1 := by
    unfold prefactor
    exact prod_le_one₀ (fun v _ => (sub_pos.mpr (weightParam_bounds hz hz1 hx v).2).le)
      (fun v _ => sub_le_self _ (weightParam_bounds hz hz1 hx v).1.le)
  have hsave := powers hm2 hz hz1.le hsmall hpre (total_cost H ha1 hk hδ hg b)
  exact LongEdge.criterion hl hu h1 h2 hmono hz hz1 hz hz1 hx hx0 (Real.exp_pos _).le hsave
    (hM a (J*a) (by omega) μ z x H hg hcount hi hj')

theorem schur_dense {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → (l 1:ℝ) ≤ C*a^2 →
      c*(a:ℝ) ≤ l 2 → m l ≤ n l := by
  obtain ⟨N,hN⟩ := dense hc hC
  refine ⟨N,?_⟩
  intro a b ha hab S T m n hm hn l hl h1 h2 h3
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab l hl h1 h2 h3

end
end FixedRank.LongScale
