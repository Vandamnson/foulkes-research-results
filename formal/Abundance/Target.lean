import Abundance.Magnitude
import Grouping.Uniform

/-! An absolute lower bound for multiplicity in a bounded ratio interval
whose left endpoint can be chosen large in terms of the desired power.
Only positive radii with one unit coordinate are used here. -/
namespace FixedRank.Abundance
open Cluster Blocks Decay TiltIntegral Weighted Finset
noncomputable section

theorem calibrated_large (d A P : ℕ) (hd : 1 ≤ d) {c D : ℝ}
    (hc : 0 < c) (hD : 0 ≤ D) :
    ∃ ε : ℝ, 0 < ε ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → (2*P+4)*a ≤ b → b ≤ A*a →
      ∀ (l : Shape (d+1)) (x w : Fin (d+2) → ℝ), IsShape a b l →
        (∀ i, 0 < x i ∧ x i ≤ 1) → Antitone x → x 0 = 1 → (∀ i, c ≤ x i^a) → Calibrated a x w →
        Contrast.Balanced x (fun i => (b:ℝ)*w i - (l i:ℝ)) →
        (∀ i, |(b:ℝ)*w i - (l i:ℝ)| ≤ D * scale d b a) → Gap x (scale d b a) ε →
        (a:ℝ)^(P*a) < (coeff b a l:ℝ) := by
  obtain ⟨K,_,N,hN⟩ := uniform_regular d A hd hc
  obtain ⟨M,hM,η,hη,hη1,T,htgt⟩ := target_lower d A (pow_pos hc (d+2)) hD K
  obtain ⟨k,hk,hgain⟩ := TiltGain.interior_gain d A hd hc
  obtain ⟨R,hR⟩ := large_gain d A P hM hk
  refine ⟨η,hη,N+T+R+d+2,?_⟩
  intro a b ha hab hb l x w hl hx ho hx0 hpow hw hbal hnear hg
  have ha1 : 1 ≤ a := by omega
  have hda : d+2 ≤ a := by omega
  have hab' : a ≤ b := (Nat.le_mul_of_pos_left a (by omega : 0 < 2*P+4)).trans hab
  have hba : a ≤ A*b := hab'.trans (hb.trans (Nat.mul_le_mul_left A hab'))
  have hx1 := fun i => And.intro (hx i).1.le (hx i).2
  have hr := hN b a (by omega) hda hb x hx1 hpow
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  have ht := htgt b a (by omega) hba l x w hl' (fun i => (hx i).1) ho hr hw
    hbal hnear η hη.le le_rfl hg
  have hj := hgain a b hda hab' hb x hx1 hpow
  have hs : 1 ≤ scale d b a := by
    unfold scale
    refine one_le_mul_of_one_le_of_one_le (Nat.one_le_cast.mpr (width_pos hda)) ?_
    simpa only [Real.sqrt_one] using Real.sqrt_le_sqrt
      (Nat.one_le_cast.mpr (ha1.trans hab') : (1:ℝ) ≤ b)
  apply hR a b (by omega) ha1 hab hb _ (by exact_mod_cast Extraction.coeff_nonneg hl')
  refine le_trans (mul_le_mul_of_nonneg_left (le_trans ?_ hj) hM.le)
    (size_lower hl' hx ho hM hs hη.le hη1 hg ht)
  exact le_mul_of_one_le_right (by positivity) (H_ge_one a b x (fun i => (hx i).1) hx0)

variable {d a b : ℕ}

private theorem prepare_unit {m : Fin (d+2) → ℝ} (hm : Antitone m) (htot : ∑ i, m i = (a : ℝ) * b)
    (ha : d+2 ≤ a) (hab : a < b) {δ ε : ℝ} (hδ : 0 < δ) (he : 0 < ε)
    (hint : ∀ i, δ * a * b ≤ m i)
    (hgap : ∀ i j, i < j → m i ≠ m j →
      (2 * (factor d : ℝ)^2 / ε) * scale d b a ≤ m i - m j) :
    ∃ x w : Fin (d+2) → ℝ, (∀ i, 0 < x i ∧ x i ≤ 1) ∧ Antitone x ∧ x 0 = 1 ∧
      (∀ i, Real.exp (-(1/δ)) ≤ x i^a) ∧ Calibrated a x w ∧
      (∀ i, (b : ℝ) * w i = m i) ∧ (∀ i j, x i = x j ↔ m i = m j) ∧
      Cluster.Gap x (scale d b a) ε := by
  let w := fun i => m i / b
  have ha0 : 0 < (a : ℝ) := Nat.cast_pos.mpr (by omega)
  have hb : 0 < (b : ℝ) := Nat.cast_pos.mpr (by omega)
  have ht : ∑ i, w i = a := by
    unfold w
    rw [← sum_div, htot, mul_div_cancel_right₀ _ hb.ne']
  have hw : Antitone w := fun _ _ hij => div_le_div_of_nonneg_right (hm hij) hb.le
  have hi : ∀ i, δ * a ≤ w i := fun i => (le_div_iff₀ hb).mpr (hint i)
  obtain ⟨x,ho,hx0,hx,hp,hmark⟩ := TiltMean.interior (by omega) hw ht hδ hi
  have hc : Calibrated a x w := ⟨fun i => (mul_pos hδ ha0).le.trans (hi i), ht, hmark⟩
  have hwm (i) : (b : ℝ) * w i = m i := mul_div_cancel₀ _ hb.ne'
  exact ⟨x,w,hx,ho,hx0,hp,hc,hwm,Grouping.rows_gap ha (by omega) he hx hx0 ho hc hwm hgap⟩


theorem many (d A P : ℕ) (hd : 1 ≤ d) {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → (2*P+4)*a ≤ b → b ≤ A*a →
      ∀ l : Shape (d+1), IsShape a b l → (∀ i, δ * a * b ≤ (l i:ℝ)) →
        (a:ℝ)^(P*a) < (coeff b a l:ℝ) := by
  let c := Real.exp (-(1/δ))
  have hc : 0 < c := Real.exp_pos _
  have hall (D : ℝ) := calibrated_large d A P hd hc (le_max_right D 0)
  choose ε he h using hall
  choose N hN using h
  let H (D : ℝ) := 2 * (factor d:ℝ)^2 / ε D + 2*D
  obtain ⟨S,hpos,hS⟩ := Grouping.shell (d+2) H
  refine ⟨S.sup N + d + 2, ?_⟩
  intro a b ha hab hb l hl hint
  let v := fun i => (l i:ℝ)
  have hlt : a < b := lt_of_lt_of_le (by rw [Nat.add_mul]; omega) hab
  have hv : Antitone v := fun _ _ hij => Nat.cast_le.mpr (hl.1 hij)
  have hs : 0 < scale d b a := scale_pos (by omega) (by omega)
  obtain ⟨D,hD,hband⟩ := hS v (scale d b a) hs
  obtain ⟨m,hm,hi,ht,hbal,hclose,hfar⟩ := Grouping.means hv hint hs (hpos D hD) hband
  have htot : ∑ i, m i = (a:ℝ)*b := by
    rw [ht]
    unfold v
    rw [← Nat.cast_sum, hl.2, Nat.cast_mul]
  have hgap : ∀ i j, i < j → m i ≠ m j →
      (2 * (factor d:ℝ)^2 / ε D) * scale d b a ≤ m i - m j := by
    intro i j hij hne
    simpa only [H,add_sub_cancel_right] using hfar i j hij hne
  obtain ⟨x,w,hx,ho,hx0,hpow,hw,hwm,heq,hg⟩ :=
    prepare_unit hm htot (by omega) hlt hδ (he D) hi hgap
  have hna : N D ≤ a := (Finset.le_sup (f := N) hD).trans (by omega)
  refine hN D a b hna hab hb l x w hl hx ho hx0 hpow hw ?_ ?_ hg
  · simp_rw [hwm]
    exact fun f hf => hbal f (fun i j h' => hf i j ((heq i j).mpr h'))
  · intro i
    rw [hwm, max_eq_left (hpos D hD).le]
    exact hclose i

end
end FixedRank.Abundance
