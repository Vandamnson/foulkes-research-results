import Cluster.Comparison
import Separated.Preparation
import Grouping.Partition

/-! At a common tilt the two bounds carry exactly the same shifted-gap
product. The exponent of the scale varies with the groups but is bounded
in terms of the rank alone. -/
namespace FixedRank.Grouping
open Cluster Blocks Decay Weighted TiltIntegral
open Extraction (H H_pos)
noncomputable section
variable {n d a b A : ℕ}

theorem transfer {s t X Y H J C M k F : ℝ} {r : ℕ} {x : Fin n → ℝ} {l : Fin n → ℕ}
    (hl : Antitone l) (hs : 0 < s) (ht : 0 < t) (hf : 1 ≤ F)
    (hc : 0 < C) (hm : 0 < M) (hh : 0 < H) (hscale : t ≤ F*s)
    (hsrc : X*s^r ≤ C * weight x l s * H) (htgt : M * weight x l t * J ≤ Y*t^r)
    (hgain : k * H ≤ J) (hk : C * F^(r + 2*pairs n) < M*k) : X < Y := by
  have hp : 0 < gapProduct x l := zero_lt_one.trans_le (gapProduct_ge_one x l hl)
  have hs' : X*s^(r+2*Blocks.count x) ≤ (C*gapProduct x l)*H := by
    rw [pow_add, ← mul_assoc]
    refine (mul_le_mul_of_nonneg_right hsrc (pow_pos hs _).le).trans (le_of_eq ?_)
    rw [weight]
    field_simp
  have ht' : (M*gapProduct x l)*J ≤ Y*t^(r+2*Blocks.count x) := by
    rw [pow_add, ← mul_assoc]
    refine le_trans (le_of_eq ?_) (mul_le_mul_of_nonneg_right htgt (pow_pos ht _).le)
    rw [weight]
    field_simp
  have hpow := pow_le_pow_right₀ hf (Nat.add_le_add_left
    (Nat.mul_le_mul_left 2 (Blocks.count_le x)) r)
  have h1 := (mul_le_mul_of_nonneg_left hpow hc.le).trans_lt hk
  refine Separated.strict_transfer hs ht (zero_lt_one.trans_le hf) (mul_pos hc hp)
    (mul_pos hm hp) hh hscale hs' ht' hgain ?_
  rw [mul_right_comm C, mul_right_comm M]
  exact mul_lt_mul_of_pos_right h1 hp

theorem gap_transfer (ha : 1 ≤ a) (hab : a ≤ b) (hd : d+2 ≤ a) (hba : b ≤ A*a)
    {x : Fin n → ℝ} {ε : ℝ} (he : 0 < ε) (hg : Gap x (scale d b a) ε) :
    Gap x (scale d a b) (((A:ℝ)+1)*ε) := by
  intro i j hij hne
  have h := hg i j hij hne
  have hp : 0 < 1 - x j / x i :=
    pos_of_mul_pos_right (zero_lt_two.trans_le h) (mul_pos he (scale_pos (ha.trans hab) hd)).le
  refine h.trans (mul_le_mul_of_nonneg_right ?_ hp.le)
  exact (mul_le_mul_of_nonneg_left (Separated.scale_transfer ha hab hd hba).1 he.le).trans_eq
    (by ring)

theorem calibrated_comparison (d A : ℕ) (hd : 1 ≤ d) {c D : ℝ} (hc : 0 < c) (hD : 0 ≤ D) :
    ∃ ε : ℝ, 0 < ε ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ (l : Shape (d+1)) (x w : Fin (d+2) → ℝ), IsShape a b l →
        (∀ i, 0 < x i ∧ x i ≤ 1) → Antitone x → (∀ i, c ≤ x i^a) → Calibrated a x w →
        Contrast.Balanced x (fun i => (b:ℝ)*w i - (l i:ℝ)) →
        (∀ i, |(b:ℝ)*w i - (l i:ℝ)| ≤ D * scale d b a) → Gap x (scale d b a) ε →
        coeff a b l < coeff b a l := by
  obtain ⟨K,_,N,hN⟩ := uniform_regular d A hd hc
  obtain ⟨K',_,P,hP⟩ := uniform_regular d A hd (pow_pos hc A)
  obtain ⟨C,hC,hsrc⟩ := source_upper d A (pow_pos (pow_pos hc A) (d+2)) K'
  obtain ⟨M,hM,η,hη,_,T,htgt⟩ := target_lower d A (pow_pos hc (d+2)) hD K
  obtain ⟨k,hk,hgain⟩ := TiltGain.interior_gain d A hd hc
  obtain ⟨R,hR⟩ := Separated.eventual_gain C M k ((A:ℝ)+1) (d+1+2*pairs (d+2)) hM hk
  let ε := min η (1/((A:ℝ)+1))
  have he : 0 < ε := by unfold ε; positivity
  have he1 : ((A:ℝ)+1)*ε ≤ 1 := by
    rw [mul_comm, ← le_div_iff₀ (by positivity)]
    exact min_le_right _ _
  refine ⟨ε,he,N+P+T+R+d+2,?_⟩
  intro a b ha hab hb l x w hl hx ho hpow hw hbal hnear hg
  have hda : d+2 ≤ a := by omega
  have ha1 : 1 ≤ a := by omega
  have hb1 := ha1.trans hab.le
  have hab' : a ≤ A*b := hab.le.trans (hb.trans (Nat.mul_le_mul_left A hab.le))
  have hx0 := fun i => (hx i).1
  have hx1 := fun i => And.intro (hx i).1.le (hx i).2
  have hreg := hN b a (by omega) hda hb x hx1 hpow
  have hreg' := hP a b (by omega) (hda.trans hab.le) hab' x hx1 (power_transfer hc.le hx1 hpow hb)
  have hs := hsrc a b ha1 hb l x hl.1 hx0 ho hreg' _ (by positivity) he1
    (gap_transfer ha1 hab.le hda hb he hg)
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  have ht := htgt b a (by omega) hab' l x w hl' hx0 ho hreg hw hbal hnear ε he.le
    (min_le_left _ _) hg
  have hj := hgain a b hda hab.le hb x hx1 hpow
  apply compare_values hx0 ho hl
  exact transfer hl.1 (scale_pos ha1 (hda.trans hab.le)) (scale_pos hb1 hda)
    (le_add_of_nonneg_left (Nat.cast_nonneg _)) hC hM (H_pos a b x hx0)
    (Separated.scale_transfer ha1 hab.le hda hb).1 hs ht hj (hR a b (by omega) hab)

end
end FixedRank.Grouping

/-! A finite choice of scales suffices to cover every interior shape.
At each scale the radius threshold may depend arbitrarily on the diameter
bound for the groups. The degree threshold is then a finite maximum. -/
namespace FixedRank.Grouping
open Finset Weighted Decay
noncomputable section

theorem interior (d A : ℕ) (hd : 1 ≤ d) {δ : ℝ} (hδ : 0 < δ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ l : Shape (d+1), IsShape a b l → (∀ i, δ * a * b ≤ (l i:ℝ)) →
        coeff a b l < coeff b a l := by
  let c := Real.exp (-(1/δ))
  have hc : 0 < c := Real.exp_pos _
  have hall (D : ℝ) := calibrated_comparison d A hd hc (le_max_right D 0)
  choose ε he h using hall
  choose N hN using h
  let H (D : ℝ) := 2 * (factor d:ℝ)^2 / ε D + 2*D
  obtain ⟨S,hpos,hS⟩ := shell (d+2) H
  refine ⟨S.sup N + d + 2, ?_⟩
  intro a b ha hab hb l hl hint
  let v := fun i => (l i:ℝ)
  have hv : Antitone v := fun _ _ hij => Nat.cast_le.mpr (hl.1 hij)
  have hs : 0 < scale d b a := scale_pos (by omega) (by omega)
  obtain ⟨D,hD,hband⟩ := hS v (scale d b a) hs
  obtain ⟨m,hm,hi,ht,hbal,hclose,hfar⟩ := means hv hint hs (hpos D hD) hband
  have htot : ∑ i, m i = (a:ℝ)*b := by
    rw [ht]
    unfold v
    rw [← Nat.cast_sum, hl.2, Nat.cast_mul]
  have hgap : ∀ i j, i < j → m i ≠ m j →
      (2 * (factor d:ℝ)^2 / ε D) * scale d b a ≤ m i - m j := by
    intro i j hij hne
    simpa only [H,add_sub_cancel_right] using hfar i j hij hne
  obtain ⟨x,w,hx,ho,hpow,hw,hwm,heq,hg⟩ :=
    prepare hm htot (by omega) hab hδ (he D) hi hgap
  have hna : N D ≤ a := (Finset.le_sup (f := N) hD).trans (by omega)
  refine hN D a b hna hab hb l x w hl hx ho hpow hw ?_ ?_ hg
  · simp_rw [hwm]
    exact fun f hf => hbal f (fun i j h' => hf i j ((heq i j).mpr h'))
  · intro i
    rw [hwm, max_eq_left (hpos D hD).le]
    exact hclose i

end
end FixedRank.Grouping
