import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Order.Monotone.Basic
import Blocks.Model
import Cluster.Factors

/-! A finite menu of separation scales. There are more disjoint open
distance intervals than ordered pairs, so some interval is empty. -/
namespace FixedRank.Grouping
open Finset
noncomputable section

private def level (H : ℝ → ℝ) : ℕ → ℝ
  | 0 => 1
  | k+1 =>
    let D := level H k
    max (D+1) (max (4*D) (H D) + 1)

private theorem level_step (H : ℝ → ℝ) (k : ℕ) :
    level H k < level H (k+1) ∧
      max (4 * level H k) (H (level H k)) + 1 ≤ level H (k+1) := by
  simp only [level]
  exact ⟨(lt_add_of_pos_right _ zero_lt_one).trans_le (le_max_left _ _), le_max_right _ _⟩

theorem shell (n : ℕ) (H : ℝ → ℝ) :
    ∃ S : Finset ℝ, (∀ D ∈ S, 0 < D) ∧
      ∀ (v : Fin n → ℝ) (s : ℝ), 0 < s → ∃ D ∈ S, ∀ i j,
        |v i - v j| ≤ D*s ∨ (max (4*D) (H D) + 1)*s ≤ |v i - v j| := by
  classical
  have hm : StrictMono (level H) := strictMono_nat_of_lt_succ fun k => (level_step H k).1
  let S := univ.image (fun k : Fin (n*n+1) => level H k.val)
  refine ⟨S, ?_, ?_⟩
  · intro D hD
    obtain ⟨k, _, rfl⟩ := mem_image.mp hD
    have h0 : 0 < level H 0 := by rw [level]; exact zero_lt_one
    exact h0.trans_le (hm.monotone (Nat.zero_le k.val))
  intro v s hs
  let dist (p : Fin n × Fin n) := |v p.1 - v p.2|
  by_contra hn
  have hbad (k : Fin (n*n+1)) : ∃ p : Fin n × Fin n,
      level H k.val * s < dist p ∧ dist p < level H (k.val+1) * s := by
    by_contra hnone
    apply hn
    refine ⟨level H k.val, mem_image.mpr ⟨k, mem_univ _, rfl⟩, ?_⟩
    intro i j
    rcases le_or_gt |v i - v j| (level H k.val * s) with h | h
    · exact Or.inl h
    · right
      have ht : level H (k.val+1) * s ≤ |v i - v j| :=
        le_of_not_gt fun h' => hnone ⟨(i,j), h, h'⟩
      exact (mul_le_mul_of_nonneg_right (level_step H k.val).2 hs.le).trans ht
  obtain ⟨f, hf⟩ := Classical.axiomOfChoice hbad
  have hsep {i j : Fin (n*n+1)} (hij : i < j) : f i ≠ f j := by
    intro he
    have hu := (hf i).2
    rw [he] at hu
    have hle := mul_le_mul_of_nonneg_right
      (hm.monotone (show i.val+1 ≤ j.val from hij)) hs.le
    exact (hu.trans_le hle).not_ge (hf j).1.le
  have hinj : Function.Injective f := by
    intro i j h
    exact le_antisymm (le_of_not_gt fun h' => hsep h' h.symm)
      (le_of_not_gt fun h' => hsep h' h)
  have hc := Fintype.card_le_of_injective f hinj
  simp only [Fintype.card_prod, Fintype.card_fin] at hc
  exact Nat.not_succ_le_self _ hc

end
end FixedRank.Grouping

/-! Average the coordinates within each group of nearby values.
The gap between the two permitted distance ranges makes proximity
transitive and prevents distinct groups from having the same mean. -/
namespace FixedRank.Grouping
open Finset

theorem means {n : ℕ} {v : Fin n → ℝ} {s D H R : ℝ}
    (hv : Antitone v) (hr : ∀ i, R ≤ v i) (hs : 0 < s) (hD : 0 < D)
    (h : ∀ i j, |v i - v j| ≤ D*s ∨ (max (4*D) H + 1)*s ≤ |v i - v j|) :
    ∃ m : Fin n → ℝ, Antitone m ∧ (∀ i, R ≤ m i) ∧ (∑ i, m i) = (∑ i, v i) ∧
      Contrast.Balanced m (fun i => m i - v i) ∧ (∀ i, |m i - v i| ≤ D*s) ∧
      ∀ i j, i < j → m i ≠ m j → (H - 2*D)*s ≤ m i - m j := by
  let δ := D*s
  let G := (max (4*D) H + 1)*s
  have hδ : 0 < δ := mul_pos hD hs
  have hG : 2*δ < G := by
    unfold δ G
    linarith only [hs, mul_pos hD hs, mul_le_mul_of_nonneg_right (le_max_left (4*D) H) hs.le]
  have small (i j) (hij : |v i - v j| ≤ 2*δ) : |v i - v j| ≤ δ :=
    (h i j).resolve_right (not_le.mpr (hij.trans_lt hG))
  have near (i j k) (hij : |v i - v j| ≤ δ) (hjk : |v j - v k| ≤ δ) :
      |v i - v k| ≤ δ := by
    apply small
    rw [two_mul]
    exact (abs_sub_le _ _ _).trans (add_le_add hij hjk)
  let S (i : Fin n) := univ.filter fun j => |v j - v i| ≤ δ
  have mem (i j) : j ∈ S i ↔ |v j - v i| ≤ δ := by simp only [S, mem_filter, mem_univ, true_and]
  have hp (i) : 0 < ((S i).card:ℝ) := by
    apply Nat.cast_pos.mpr
    exact card_pos.mpr ⟨i, (mem i i).mpr (by rw [sub_self, abs_zero]; exact hδ.le)⟩
  have same (i j) (hij : |v i - v j| ≤ δ) : S i = S j := by
    have hji : |v j - v i| ≤ δ := by rw [abs_sub_comm]; exact hij
    ext k
    rw [mem, mem]
    exact ⟨fun hki => near k i j hki hij, fun hkj => near k j i hkj hji⟩
  let m (i : Fin n) := (∑ j ∈ S i, v j) / ((S i).card:ℝ)
  have lower (i) (z : ℝ) (hz : ∀ j ∈ S i, z ≤ v j) : z ≤ m i := by
    unfold m
    rw [le_div_iff₀ (hp i), mul_comm, ← nsmul_eq_mul, ← sum_const]
    exact sum_le_sum hz
  have upper (i) (z : ℝ) (hz : ∀ j ∈ S i, v j ≤ z) : m i ≤ z := by
    unfold m
    rw [div_le_iff₀ (hp i), mul_comm z, ← nsmul_eq_mul, ← sum_const]
    exact sum_le_sum hz
  have close (i) : |m i - v i| ≤ δ := by
    have hlo : v i - δ ≤ m i := by
      refine lower i _ fun j hj => ?_
      linarith only [(abs_le.mp ((mem i j).mp hj)).1]
    have hhi : m i ≤ v i + δ := by
      refine upper i _ fun j hj => ?_
      linarith only [(abs_le.mp ((mem i j).mp hj)).2]
    exact abs_le.mpr ⟨by linarith only [hlo], by linarith only [hhi]⟩
  have eq_iff (i j) : m i = m j ↔ |v i - v j| ≤ δ := by
    constructor
    · intro he
      have hi := abs_le.mp (close i)
      have hj := abs_le.mp (close j)
      apply small
      apply abs_le.mpr
      constructor <;> linarith only [hi.1, hi.2, hj.1, hj.2, he]
    · intro hij
      unfold m
      rw [same i j hij]
  have bal : Contrast.Balanced m (fun i => m i - v i) := by
    apply Blocks.balanced_of_fibers
    intro b hb
    obtain ⟨i, _, rfl⟩ := mem_image.mp hb
    have hf : univ.filter (fun j => m j = m i) = S i := by
      ext j
      simp only [mem_filter, mem, mem_univ, true_and, eq_iff]
    have hc : (∑ j ∈ S i, m j) = ∑ _j ∈ S i, m i :=
      sum_congr rfl fun j hj => (eq_iff j i).mpr ((mem i j).mp hj)
    rw [hf, sum_sub_distrib, hc, sum_const, nsmul_eq_mul]
    unfold m
    rw [mul_div_cancel₀ _ (hp i).ne', sub_self]
  have he := Contrast.balance_sum bal
  rw [sum_sub_distrib, sub_eq_zero] at he
  have far (i j) (hij : i ≤ j) (hne : m i ≠ m j) : G - 2*δ ≤ m i - m j := by
    have hfar : G ≤ |v i - v j| := (h i j).resolve_left (mt (eq_iff i j).mpr hne)
    rw [abs_of_nonneg (sub_nonneg.mpr (hv hij))] at hfar
    linarith only [hfar, (abs_le.mp (close i)).1, (abs_le.mp (close j)).2]
  refine ⟨m, ?_, fun i => lower i R (fun j _ => hr j), he, bal, close, ?_⟩
  · intro i j hij
    by_cases hne : m i = m j
    · exact hne.ge
    · exact sub_nonneg.mp ((sub_nonneg.mpr hG.le).trans (far i j hij hne))
  · intro i j hij hne
    refine le_trans ?_ (far i j hij.le hne)
    unfold G δ
    linarith only [hs, mul_le_mul_of_nonneg_right (le_max_right (4*D) H) hs.le]

end FixedRank.Grouping

/-! Calibrate at a real target vector that may be constant on blocks.
Equality of the radii is equivalent to equality of the means, and
only the gaps between distinct means enter the separation condition. -/
namespace FixedRank.Grouping
open Finset Decay Weighted TiltIntegral
open Concentration (charSum charSum_zero)
noncomputable section
variable {d a b : ℕ}

theorem rows_gap {ε : ℝ} {x w m : Fin (d+2) → ℝ}
    (ha : d+2 ≤ a) (hb : 1 ≤ b) (he : 0 < ε)
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (hx0 : x 0 = 1) (ho : Antitone x)
    (hw : Calibrated a x w) (hwm : ∀ i, (b : ℝ) * w i = m i)
    (hgap : ∀ i j, i < j → m i ≠ m j →
      (2 * (factor d : ℝ)^2 / ε) * scale d b a ≤ m i - m j) :
    (∀ i j, x i = x j ↔ m i = m j) ∧ Cluster.Gap x (scale d b a) ε := by
  have hb' : 0 < (b : ℝ) := Nat.cast_pos.mpr hb
  have hf : 0 < (factor d : ℝ) := Nat.cast_pos.mpr (by unfold factor; omega)
  have hs : 0 < scale d b a := scale_pos hb ha
  have h0 : ∀ i, 0 ≤ x i := fun i => (hx i).1.le
  have hp : 0 < charSum x a := by
    have hm : Monotone (charSum x) := monotone_nat_of_le_succ (TiltMean.insert_unit h0 hx0)
    have h := hm (Nat.zero_le a)
    rw [charSum_zero] at h
    exact zero_lt_one.trans_le h
  have heq (i j : Fin (d+2)) : x i = x j ↔ m i = m j := by
    have hm : TiltGain.marked x a i = TiltGain.marked x a j ↔ x i = x j :=
      TiltMean.equal_iff h0 hx0 (by omega)
    rw [hw.marks, hw.marks] at hm
    rw [← hwm i, ← hwm j]
    exact ⟨fun h => congrArg ((b : ℝ) * ·) (mul_right_cancel₀ hp.ne' (hm.mpr h)),
      fun h => hm.mp (congrArg (· * charSum x a) (mul_left_cancel₀ hb'.ne' h))⟩
  refine ⟨heq, ?_⟩
  intro i j hij hne
  have hq := (div_lt_one (hx i).1).mpr (lt_of_le_of_ne (ho hij.le) hne.symm)
  have hmark := TiltMean.gap_control h0 (div_nonneg (h0 j) (h0 i)) hq.le
    (div_mul_cancel₀ (x j) (hx i).1.ne').symm a
  rw [hw.marks, hw.marks, ← sub_mul] at hmark
  have hd := mul_le_mul_of_nonneg_left (le_of_mul_le_mul_right hmark hp) hb'.le
  rw [mul_sub, hwm i, hwm j] at hd
  have hwidth : (a : ℝ) ≤ (factor d : ℝ) * (width d a : ℝ) := by
    exact_mod_cast (Nat.le_succ a).trans (width_cover ha)
  have hδ := sub_nonneg.mpr hq.le
  apply le_of_mul_le_mul_right _ (show 0 < (factor d : ℝ)^2 * scale d b a by positivity)
  calc
    _ = ε * ((2 * (factor d : ℝ)^2 / ε) * scale d b a) := by
      rw [← mul_assoc ε, mul_div_cancel₀ _ he.ne', mul_assoc]
    _ ≤ ε * (m i - m j) :=
      mul_le_mul_of_nonneg_left (hgap i j hij (mt (heq i j).mpr hne)) he.le
    _ ≤ ε * ((b : ℝ) * ((1 - x j / x i) * (a : ℝ)^2)) := mul_le_mul_of_nonneg_left hd he.le
    _ ≤ ε * ((b : ℝ) * ((1 - x j / x i) * ((factor d : ℝ) * (width d a : ℝ))^2)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Nat.cast_nonneg _) hwidth 2)
          hδ) hb'.le) he.le
    _ = _ := by
      unfold scale
      conv_lhs => rw [← Real.sq_sqrt hb'.le]
      ring

theorem prepare {m : Fin (d+2) → ℝ} (hm : Antitone m) (htot : ∑ i, m i = (a : ℝ) * b)
    (ha : d+2 ≤ a) (hab : a < b) {δ ε : ℝ} (hδ : 0 < δ) (he : 0 < ε)
    (hint : ∀ i, δ * a * b ≤ m i)
    (hgap : ∀ i j, i < j → m i ≠ m j →
      (2 * (factor d : ℝ)^2 / ε) * scale d b a ≤ m i - m j) :
    ∃ x w : Fin (d+2) → ℝ, (∀ i, 0 < x i ∧ x i ≤ 1) ∧ Antitone x ∧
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
  exact ⟨x,w,hx,ho,hp,hc,hwm,rows_gap ha (by omega) he hx hx0 ho hc hwm hgap⟩

end
end FixedRank.Grouping
