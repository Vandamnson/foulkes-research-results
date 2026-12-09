import BoundedGain.Layers
import BoundedGain.Peak
import BoundedGain.Moments
import BoundedGain.Saving
import BoundedGain.Scalar

namespace FixedRank.BoundedGain
open Finset EdgeWall Conditioned BinarySource
noncomputable section

theorem short {c C : ℝ} (hc : 0 < c) (hC : 0 < C) :
    ∃ J : ℕ, 3 ≤ J ∧ ∃ δ : ℝ, 0 < δ ∧ ∃ M : ℕ,
    ∀ a b : ℕ, M ≤ a → J*a ≤ b → b ≤ (J+1)*a →
    ∀ l : Shape 2, IsShape b a l → l 0 ≤ l 1+1 →
      c*(a:ℝ) ≤ l 2 → (l 2:ℝ) ≤ C*a → Gain δ b a l := by
  obtain ⟨J,hJ,δ,hδ,hsave⟩ := saving hc hC
  let c' := min 1 c
  have hc' : 0 < c' := lt_min zero_lt_one hc
  obtain ⟨ε,ρ,hε,hρ,hρ1,N,hN⟩ :=
    WideEdge.data (by positivity : 0 < ((J+1:ℕ):ℝ)) hc' hC
  obtain ⟨P,hP⟩ := peak hε hρ.le hρ1 hδ
  refine ⟨J,hJ,δ,hδ,N+P+2,?_⟩
  intro a b ha hjb hb l hl hclose h2 h3
  have hab : 3*a ≤ b := (Nat.mul_le_mul_right a hJ).trans hjb
  have ha2 : 2 ≤ a := by omega
  have ha1 : 1 ≤ a := by omega
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hl' : IsShape a b l := ⟨hl.1,hl.2.trans (Nat.mul_comm b a)⟩
  have h1 : 1*(a:ℝ)^2 ≤ l 1 := by
    rw [one_mul]
    have hs := hl.2
    rw [Fin.sum_univ_three] at hs
    have h12 := hl.1 (by decide : (1:Fin 3) ≤ 2)
    have hh := Nat.mul_le_mul_right a hab
    rw [Nat.mul_assoc] at hh
    exact_mod_cast (show a^2 ≤ l 1 by rw [sq]; omega)
  have hw : width l ≤ 2 := by
    have h : (l 0:ℝ) ≤ l 1+1 := by exact_mod_cast hclose
    unfold width
    linarith only [h]
  have hh : width l^2 ≤ 4*(a:ℝ)^3 := by
    have hh' := pow_le_pow_left₀ (zero_le_one.trans (width_ge l hl.1)) hw 2
    linarith only [hh',one_le_pow₀ (Nat.one_le_cast.mpr ha1 : (1:ℝ) ≤ a) (n:=3)]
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
    have he := hl'.2
    rw [Fin.sum_univ_three] at he
    have he' : (l 0:ℝ)+l 1+l 2 = (a:ℝ)*b := by exact_mod_cast he
    unfold m
    linarith
  have h1' : c'*(a:ℝ)^2 ≤ m :=
    (mul_le_mul_of_nonneg_right (min_le_left 1 c) (sq_nonneg _)).trans (h1.trans hm)
  have h2' : c'*(a:ℝ) ≤ l 2 :=
    (mul_le_mul_of_nonneg_right (min_le_right 1 c) ha0.le).trans h2
  obtain ⟨z,x,hz,hzr,hx0,_,hx,htie,ht,hq,hzt,hcount,hi,hj⟩ :=
    hN a b (by omega) (by omega) (by exact_mod_cast hb) d ho hp hs h1' h2' h3
  have hz1 := hzr.trans_lt hρ1
  have hx1 : x 1 = 1 := (htie 1 0 rfl).trans hx0
  have hpeak := hP a b (by omega) l hl z x hz hzr hx0 hx1 hx ht hq hzt hcount hi hj hh
  rw [hx1] at hcount hj
  have hx2 := (hx 2).1
  have hx2' := (hx 2).2
  have hmain := hsave a b (l 2) ha2 hjb h2 h3 z (x 2) hz hz1 hx2 hx2'
    (count_upper hz hz1 hx2 hx2' hcount hj)
    (radius_lower ha1 hz hz1 hx2 hx2' hj)
  exact normalized ha1 hz hz1 hx2 hx2' (prefactor_pos a hz hz1 hx)
    (prefactor_bound ha2 hz hz1 hx hx0 hx1) hmain hpeak

end
end FixedRank.BoundedGain
