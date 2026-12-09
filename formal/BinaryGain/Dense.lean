import PowerEdge.Dense
import BinarySource.Cost

/-! The product estimate permits a fixed cut even when the normalized
second row is arbitrarily large. Only the two-layer gain at the cut
depends on the range of the third row. -/
namespace FixedRank.BinaryGain
open Finset BinarySource
noncomputable section

theorem split_target {a b m k : ℕ} {l : Shape 2} (hl : IsShape a b l)
    (hb : b=m+2*k) (hsmall : 3*l 2 ≤ m*a) (hlarge : m*a ≤ l 1) :
    ∃ ν μ : Shape 2, IsShape (2*k) a ν ∧ ν 2 = 0 ∧ IsShape m a μ ∧
      μ 2 = l 2 ∧ μ 0 ≤ μ 1+1 ∧ ν+μ = l := by
  have he := hl.2.trans (Nat.mul_comm a b)
  rw [Fin.sum_univ_three] at he
  obtain ⟨u,v,hvu,hsv,hclose,huv,hup,hvr,hres,_,hsum⟩ :=
    PowerEdge.balanced_parts (L:=0) he (hl.1 (by decide : (0:Fin 3) ≤ 1)) hb hsmall hlarge
  let μ : Shape 2 := ![u,v,l 2]
  let ν : Shape 2 := ![l 0-u,l 1-v,0]
  have hu : IsShape m a μ := by
    refine ⟨PowerEdge.sorted hvu hsv,?_⟩
    rw [Fin.sum_univ_three]
    exact huv
  have hv : IsShape (2*k) a ν := by
    refine ⟨PowerEdge.sorted hres (Nat.zero_le _),?_⟩
    rw [Fin.sum_univ_three]
    change (l 0-u)+(l 1-v)+0 = _
    rw [Nat.add_zero,hsum]
  refine ⟨ν,μ,hv,rfl,hu,rfl,hclose,?_⟩
  rw [add_comm]
  funext i
  fin_cases i
  · exact Nat.add_sub_of_le hup
  · exact Nat.add_sub_of_le hvr
  · exact Nat.add_zero _

theorem reduce (P : ℕ → ℕ → Prop) {c δ u : ℝ} {J M : ℕ}
    (hc : 0 < c) (hδ : 0 < δ) (hu : 0 < u) (hu1 : u ≤ 1) (hJ : 3 ≤ J)
    (hg : ∀ a m : ℕ, M ≤ a → J*a ≤ m → m ≤ (J+1)*a →
      ∀ μ : Shape 2, IsShape m a μ → μ 0 ≤ μ 1+1 → c*a ≤ μ 2 →
      (μ 2:ℝ) ≤ u*a^2 → P a (μ 2) → Gain δ m a μ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 → P a (l 2) → Compare a b l := by
  obtain ⟨N,C,hN⟩ := sufficient (J+1) hδ
  let W := max C (J+2)
  have hW : 0 < (W:ℝ) := by
    exact Nat.cast_pos.mpr (lt_of_lt_of_le (by omega : 0 < J+2) (le_max_right _ _))
  obtain ⟨Q,hQ⟩ := ScaleWeyl.square hu
  obtain ⟨R,hR⟩ := LongScale.dense hc hW
  refine ⟨M+N+Q+R+1,?_⟩
  intro a b ha hab l hl hr hs hp
  have ha1 : 1 ≤ a := by omega
  rcases le_total (a^2) b with hq|hq
  · exact Radial.Words.quadratic_compare hl ha1 (by omega)
      ((Nat.mul_le_mul_left a (Nat.sub_le a 1)).trans (by rw [← sq]; exact hq))
  rcases le_total (l 1) (W*a^2) with hsmall | hbig
  · exact hR a b (by omega) hab l hl hr (by exact_mod_cast hsmall) hs
  rcases le_total (u*(a:ℝ)^2) (l 2:ℝ) with hhigh | hlow
  · exact hQ a b (by omega) hab l hl hhigh
  have hlast : l 2 ≤ a^2 := by
    exact_mod_cast hlow.trans (mul_le_of_le_one_left (sq_nonneg _) hu1)
  have hcut := (Nat.mul_le_mul_right (a^2) (le_max_right C (J+2))).trans hbig
  obtain ⟨m,k,hm,hma,_,hb,h3,hsize⟩ :=
    PowerEdge.cut (L:=0) (N:=0) (by omega) hJ hl hcut hlast
  obtain ⟨ν,μ,hν,hz,hμ,h2,hclose,he⟩ := split_target hl hb h3 hsize
  have hb' : b = 2*k+m := hb.trans (Nat.add_comm _ _)
  have hc' := (Nat.mul_le_mul_right (a^2) (le_max_left C (J+2))).trans hbig
  apply hN a b (2*k) m (by omega) hq hb' hma l ν μ hl hν hz hμ he hc'
  rw [← h2] at hs hlow hp
  exact hg a m (by omega) hm hma μ hμ hclose hs hlow hp

theorem moving :
    ∃ D : ℝ, 0 < D ∧ ∀ c : ℝ, 0 < c →
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → D*(a:ℝ) ≤ l 2 → Compare a b l := by
  obtain ⟨D,K,u,hD,_,hu,hu1,M,hM⟩ := PowerEdge.balanced (by norm_num : (0:ℝ) < 4)
  obtain ⟨T,_,hT⟩ := PowerEdge.crossover (K:=K) 0 (by norm_num : (0:ℝ) < 15)
  let L := max D T
  have hL : 0 < L := hD.trans_le (le_max_left _ _)
  refine ⟨L,hL,?_⟩
  intro c hc
  let P := fun a s : ℕ => L*(a:ℝ) ≤ s
  have hg : ∀ a m : ℕ, M+1 ≤ a → 3*a ≤ m → m ≤ (3+1)*a →
      ∀ μ : Shape 2, IsShape m a μ → μ 0 ≤ μ 1+1 → min c L*a ≤ μ 2 →
      (μ 2:ℝ) ≤ u*a^2 → P a (μ 2) → Gain 1 m a μ := by
    intro a m ha hm hma μ hμ hclose _ hlow hp
    have ha1 : 1 ≤ a := by omega
    have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
    have hs : L ≤ (μ 2:ℝ)/a := (le_div_iff₀ ha0).mpr hp
    have hD' := (le_div_iff₀ ha0).mp ((le_max_left D T).trans hs)
    obtain ⟨z,hz,hz1,hzk,hgain⟩ := hM a m (by omega) hm
      (by exact_mod_cast (show m ≤ 4*a by omega)) μ hμ hclose hD' hlow
    have hh := hT a m 15 ((μ 2:ℝ)/a) z hm (by norm_num)
      ((le_max_right D T).trans hs) (by simp) hz hz1 hzk
    exact le_of_mul_le_mul_left
      ((mul_le_mul_of_nonneg_left (margin_cost ha1 hma) (pow_nonneg hz.le m)).trans
        (hh.trans hgain)) (pow_pos hz m)
  obtain ⟨N,hN⟩ := reduce P (lt_min hc hL) zero_lt_one hu hu1 (le_refl 3) hg
  refine ⟨N,?_⟩
  intro a b ha hab l hl hr hs
  exact hN a b ha hab l hl
    ((mul_le_mul_of_nonneg_right (min_le_left _ _) (sq_nonneg _)).trans hr)
    ((mul_le_mul_of_nonneg_right (min_le_right _ _) (Nat.cast_nonneg _)).trans hs) hs

end
end FixedRank.BinaryGain
