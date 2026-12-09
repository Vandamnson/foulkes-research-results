import PowerEdge.Target
import LongScale.Dense
import FixedRank.WideReduction

namespace FixedRank.PowerEdge
open Finset
noncomputable section

theorem cut {a b J L N : ℕ} (ha : L+N+1 ≤ a) (hJ : 3 ≤ J)
    {l : Shape 2} (hl : IsShape a b l) (hr : (J+2)*a^2 ≤ l 1) (hs : l 2 ≤ a^2) :
    ∃ m k : ℕ, J*a ≤ m ∧ m ≤ (J+1)*a ∧ m+N ≤ b ∧ b=m+2*k ∧
      3*l 2 ≤ m*a ∧ m*a + L ≤ l 1 := by
  have ha1 : 1 ≤ a := by omega
  have htot := hl.2
  rw [Fin.sum_univ_three,Nat.mul_comm a b] at htot
  rw [sq,← Nat.mul_assoc] at hr
  have hb : (J+2)*a ≤ b := Nat.le_of_mul_le_mul_right (hr.trans (by omega)) ha1
  rw [Nat.add_mul] at hb
  let m := J*a+(b-J*a)%2
  have hmin : J*a ≤ m := Nat.le_add_right _ _
  have hmax : m ≤ J*a+1 := by unfold m; omega
  have hplus : m+1 ≤ (J+2)*a := by rw [Nat.add_mul]; omega
  refine ⟨m,(b-J*a)/2,hmin,by rw [Nat.add_mul]; omega,by omega,by unfold m; omega,?_,?_⟩
  · refine (Nat.mul_le_mul_left 3 hs).trans ?_
    rw [sq,← Nat.mul_assoc]
    exact Nat.mul_le_mul_right a ((Nat.mul_le_mul_right a hJ).trans hmin)
  · refine le_trans ?_ ((Nat.mul_le_mul_right a hplus).trans hr)
    rw [Nat.add_mul m 1 a,one_mul]
    omega

theorem crossover (p : ℕ) {C K : ℝ} (hc : 0 < C) :
    ∃ T : ℝ, 1 ≤ T ∧ ∀ (a m : ℕ) (R S z : ℝ), (p+3)*a ≤ m →
    0 ≤ R → T ≤ S → R ≤ C*S^p → 0 < z → z ≤ 1 → z*S ≤ K →
    z^m * (Real.exp 3 * (2*(1+R)*(1+S)))^a ≤ Real.exp (-(a:ℝ)) := by
  let A := 4*Real.exp 3*(1+C)*K^(p+3)
  refine ⟨max 1 (A/Real.exp (-1)), le_max_left _ _, ?_⟩
  intro a m R S z hm hR hS hRS hz hz1 hK
  obtain ⟨hs,he⟩ := max_le_iff.mp hS
  have hs0 := zero_lt_one.trans_le hs
  have h1 : 1+R ≤ (1+C)*S^p := by
    rw [add_mul,one_mul]
    exact add_le_add (one_le_pow₀ hs) hRS
  have h2 : 1+S ≤ 2*S := by linarith only [hs]
  have h3 : z^(p+3) * (Real.exp 3 * (2*(1+R)*(1+S))) ≤ Real.exp (-1) := by
    apply le_of_mul_le_mul_right _ (sq_pos_of_pos hs0)
    calc
      _ ≤ z^(p+3) * (Real.exp 3 * (2*((1+C)*S^p)*(2*S))) * S^2 := by gcongr
      _ = 4*Real.exp 3*(1+C)*(z*S)^(p+3) := by rw [mul_pow,pow_add S]; ring
      _ ≤ A := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hK _) (by positivity)
      _ ≤ _ := ((div_le_iff₀ (Real.exp_pos _)).mp he).trans
        (by
          rw [mul_comm S]
          exact mul_le_mul_of_nonneg_left
            (by rw [sq]; exact le_mul_of_one_le_right hs0.le hs) (Real.exp_pos _).le)
  refine (mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one hz.le hz1 hm)
    (by positivity : 0 ≤ (Real.exp 3 * (2*(1+R)*(1+S)))^a)).trans ?_
  rw [pow_mul,← mul_pow,show -(a:ℝ) = (a:ℝ)*(-1) by ring,Real.exp_nat_mul]
  exact pow_le_pow_left₀ (by positivity) h3 _


theorem dense (p : ℕ) {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 →
      (l 1:ℝ)/(a:ℝ)^2 ≤ C*((l 2:ℝ)/a)^p → Compare a b l := by
  let J := p+3
  have hJ : 3 ≤ J := by unfold J; omega
  obtain ⟨L,N,hN⟩ := transfer
  obtain ⟨D,K,u,_,_,hu,hu1,M,hM⟩ := balanced (by positivity : 0 < ((J+1:ℕ):ℝ))
  obtain ⟨T,_,hT⟩ := crossover (K:=K) p hC
  let V := max D T
  let W := max ((J+2:ℕ):ℝ) (C*V^p)
  have hW : 0 < W := lt_of_lt_of_le (by positivity) (le_max_left _ _)
  obtain ⟨P,hP⟩ := LongScale.dense hc hW
  obtain ⟨Q,hQ⟩ := ScaleWeyl.square hu
  refine ⟨L+N+1+M+P+Q,?_⟩
  intro a b ha hab l hl hr hs hpow
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hs0 := (mul_pos hc ha0).trans_le hs
  have hr0 := (mul_pos hc (sq_pos_of_pos ha0)).trans_le hr
  rcases le_total (l 1:ℝ) (W*(a:ℝ)^2) with hsmall | hbig
  · exact hP a b (by omega) hab l hl hr hsmall hs
  rcases le_total (u*(a:ℝ)^2) (l 2:ℝ) with hhigh | hlow
  · exact hQ a b (by omega) hab l hl hhigh
  rcases le_total ((l 2:ℝ)/a) V with h | h
  · have hR := hpow.trans (mul_le_mul_of_nonneg_left
      (pow_le_pow_left₀ (by positivity) h p) hC.le)
    exact hP a b (by omega) hab l hl hr ((div_le_iff₀ (by positivity)).mp
      (hR.trans (le_max_right _ _))) hs
  have hcut : (J+2)*a^2 ≤ l 1 := by
    have h' := (mul_le_mul_of_nonneg_right (le_max_left ((J+2:ℕ):ℝ) (C*V^p))
      (sq_nonneg (a:ℝ))).trans hbig
    exact_mod_cast h'
  have hlast : l 2 ≤ a^2 := by
    exact_mod_cast hlow.trans (mul_le_of_le_one_left (sq_nonneg _) hu1)
  obtain ⟨m,k,hjm,hm,hmb,hb,h3,hsize⟩ :=
    cut (L:=L) (N:=N) (by omega) hJ hl hcut hlast
  obtain ⟨μ,hμ,h2,hgap,hmono⟩ := hN a b m (by omega) hmb k hb l hl h3 hsize
  have hD' := (le_div_iff₀ ha0).mp ((le_max_left D T).trans h)
  rw [← h2] at hD' hlow
  obtain ⟨z,hz,hz1,hzk,hgain⟩ := hM a m (by omega)
    ((Nat.mul_le_mul_right a hJ).trans hjm) (by exact_mod_cast hm) μ hμ hgap hD' hlow
  rw [h2] at hzk
  have hh := hT a m ((l 1:ℝ)/(a:ℝ)^2) ((l 2:ℝ)/a) z hjm (by positivity)
    ((le_max_right D T).trans h) hpow hz hz1 hzk
  have hsrc := source hl ha1 (Nat.cast_pos.mp hr0) (Nat.cast_pos.mp hs0)
  apply le_trans _ hmono
  apply (Int.cast_le (R:=ℝ)).mp
  exact le_of_mul_le_mul_left
    ((mul_le_mul_of_nonneg_left hsrc (pow_nonneg hz.le m)).trans (hh.trans hgain))
    (pow_pos hz m)

theorem schur_dense (p : ℕ) {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l →
      c*(a:ℝ)^2 ≤ l 1 → c*(a:ℝ) ≤ l 2 →
      (l 1:ℝ)/(a:ℝ)^2 ≤ C*((l 2:ℝ)/a)^p → m l ≤ n l := by
  obtain ⟨N,hN⟩ := dense p hc hC
  refine ⟨N,?_⟩
  intro a b ha hab S T m n hm hn l hl h1 h2 h3
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl, ← schur_extraction hn hl']
  exact hN a b ha hab l hl h1 h2 h3

end
end FixedRank.PowerEdge
