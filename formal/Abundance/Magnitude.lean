import Extraction.Density
import FixedRank.PackEquiv
import Decay.Box
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Ring
import Cluster.Factors
import Cluster.Comparison

/-! A coarse source bound from the character at unit radii.
Enumerating each multiset by an ordered tuple can only increase the count. -/
namespace FixedRank.Abundance
open Finset Extraction Concentration
variable {a b d : ℕ}

theorem sym_card_le (ι : Type*) [Fintype ι] [DecidableEq ι] (a : ℕ) :
    Fintype.card (Sym ι a) ≤ Fintype.card ι ^ a := by
  let q : (Fin a → ι) → Sym ι a := fun f => ⟨univ.val.map f, by simp⟩
  have hq : Function.Surjective q := by
    intro s
    obtain ⟨f,hf⟩ := multiset_enumerate s.val s.property
    exact ⟨f, Subtype.ext hf⟩
  simpa only [Fintype.card_fun, Fintype.card_fin] using Fintype.card_le_of_surjective q hq

theorem source_cap {l : Shape (d+1)} (hl : IsShape a b l) (ha : 2 ≤ a) (hb : b ≤ a^2) :
    (coeff a b l : ℝ) ≤ (a:ℝ)^(3*(d+2)*a) := by
  have hu : (coeff a b l : ℝ) ≤ (Fintype.card (Sym (Letters d b) a) : ℝ) := by
    simpa only [H, charSum, mass_fullSum, mon, one_pow, prod_const_one, one_mul,
      sum_const, card_univ, nsmul_eq_mul, mul_one] using
      scaled_coeff_le hl (fun _ => 1) (fun _ => zero_lt_one)
  have hbase : b+1 ≤ a^3 := by
    have hs := Nat.pow_le_pow_left ha 2
    have hm := Nat.mul_le_mul_left (a^2) ha
    rw [pow_succ a 2]
    omega
  have hletters : Fintype.card (Letters d b) ≤ a^(3*(d+2)) := by
    calc
      _ ≤ (b+1)^(d+1) := Decay.letters_card_le d b
      _ ≤ (b+1)^(d+2) := Nat.pow_le_pow_right (Nat.succ_pos _) (Nat.le_succ _)
      _ ≤ (a^3)^(d+2) := Nat.pow_le_pow_left hbase _
      _ = _ := (Nat.pow_mul a 3 (d+2)).symm
  have hc := (sym_card_le (Letters d b) a).trans (Nat.pow_le_pow_left hletters a)
  rw [← Nat.pow_mul] at hc
  exact hu.trans (by exact_mod_cast hc)

end FixedRank.Abundance

/-! An elementary growth comparison in the long range. Two powers
of the larger base pay for each power of the smaller degree. -/
namespace FixedRank.Abundance

theorem growth (P r : ℕ) (C k : ℝ) (hk : 0 < k) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → (2*P+4)*a ≤ b →
      C * (a:ℝ)^r * (a:ℝ)^(P*a) < (k*a)^(b-a) := by
  obtain ⟨M,hM⟩ := exists_nat_gt (max C (max (1/k) (1/k^2)))
  refine ⟨max (r+1) M, ?_⟩
  intro a b ha hb
  obtain ⟨hr,hMa⟩ := max_le_iff.mp ha
  have ha' : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have h := hM.trans_le (Nat.cast_le.mpr hMa)
  obtain ⟨hC,hh⟩ := max_lt_iff.mp h
  obtain ⟨hk',hk''⟩ := max_lt_iff.mp hh
  have hbase : 1 ≤ k * (a:ℝ) := by
    rw [mul_comm]
    exact (div_le_iff₀ hk).mp hk'.le
  have hsquare : (a:ℝ) ≤ (k*a)^2 := by
    have h₁ : 1 ≤ (a:ℝ) * k^2 := (div_le_iff₀ (pow_pos hk 2)).mp hk''.le
    calc
      _ ≤ (a:ℝ) * ((a:ℝ) * k^2) := le_mul_of_one_le_right ha'.le h₁
      _ = _ := by ring
  have hexp : 2 * (1+r+P*a) ≤ b-a := by
    rw [Nat.add_mul, Nat.mul_assoc] at hb
    omega
  calc
    _ < (a:ℝ) * (a:ℝ)^r * (a:ℝ)^(P*a) :=
      mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right hC (pow_pos ha' _)) (pow_pos ha' _)
    _ = (a:ℝ)^(1+r+P*a) := by rw [pow_add, pow_add, pow_one]
    _ ≤ ((k*a)^2)^(1+r+P*a) := pow_le_pow_left₀ ha'.le hsquare _
    _ = (k*a)^(2*(1+r+P*a)) := (pow_mul _ _ _).symm
    _ ≤ _ := pow_le_pow_right₀ hbase hexp

end FixedRank.Abundance

/-! At a normalized positive diagonal the pure first-coordinate letter
contributes one. Between distinct radius classes the gap condition
gives a uniform lower bound after multiplying by a power of the scale. -/
namespace FixedRank.Abundance
open Finset Blocks Extraction
open Concentration (Letters)
noncomputable section
variable {d : ℕ}

theorem H_ge_one (a g : ℕ) (x : Fin (d+2) → ℝ) (hx : ∀ i, 0 < x i) (hx0 : x 0 = 1) :
    1 ≤ H a g x := by
  let z : Letters d g := ⟨fun _ => 0, by simp⟩
  have hz : basisWeight x z = 1 := by
    rw [basisWeight, mon, Fin.prod_univ_succ, hx0, one_pow, one_mul]
    exact prod_eq_one fun i _ => by rw [expandLetter_succ]; exact pow_zero (x i.succ)
  have hm : Concentration.mass (basisWeight x) (Sym.replicate a z).val = 1 := by
    change ((Multiset.replicate a z).map (basisWeight x)).prod = 1
    rw [Multiset.map_replicate, Multiset.prod_replicate, hz, one_pow]
  unfold H Concentration.charSum
  refine hm.ge.trans (single_le_sum (f := fun s : Sym (Letters d g) a =>
    Concentration.mass (basisWeight x) s.val) ?_ (mem_univ (Sym.replicate a z)))
  intro v _
  rw [mass_fullSum]
  exact (mon_pos x _ hx).le

theorem mon_le_one {x : Fin (d+2) → ℝ} (l : Shape (d+1))
    (hx : ∀ i, 0 < x i ∧ x i ≤ 1) : mon x l ≤ 1 := by
  unfold mon
  exact prod_le_one₀ (fun i _ => pow_nonneg (hx i).1.le _)
    (fun i _ => pow_le_one₀ (hx i).1.le (hx i).2)

theorem crossBase_lower {x : Fin (d+2) → ℝ} {s ε : ℝ}
    (hx : ∀ i, 0 < x i) (ho : Antitone x) (hs : 1 ≤ s)
    (he : 0 ≤ ε) (he1 : ε ≤ 1) (hg : Cluster.Gap x s ε) :
    1 ≤ crossBase x * s ^ Weighted.pairs (d+2) := by
  have hs0 := zero_le_one.trans hs
  have hbase : crossBase x = ∏ p ∈ crossRoots x, (1 - x p.1 / x p.2) := by
    rw [crossBase, crossRoots, prod_sigma]
  calc
    1 ≤ crossBase x * (ε * s) ^ (crossRoots x).card := by
      rw [hbase, ← prod_const, ← prod_mul_distrib]
      apply one_le_prod₀
      rintro ⟨j,i⟩ hp
      obtain ⟨hij,hne⟩ := mem_crossRoots.mp hp
      rw [mul_comm]
      exact one_le_two.trans (hg i j hij hne)
    _ ≤ crossBase x * s ^ Weighted.pairs (d+2) := by
      apply mul_le_mul_of_nonneg_left _ (crossBase_pos hx ho).le
      exact (pow_le_pow_left₀ (mul_nonneg he hs0) (mul_le_of_le_one_left hs0 he1) _).trans
        (pow_le_pow_right₀ hs (card_crossRoots_le x))

end
end FixedRank.Abundance

/-! Only a fixed power of the scale is lost when passing from the
positive tilted character to the actual target coefficient. -/
namespace FixedRank.Abundance
open Blocks Cluster Weighted Decay TiltIntegral
open Extraction (H H_pos mon coeff_nonneg)
noncomputable section
variable {d a b : ℕ}

def cost (d : ℕ) := d+1 + 2*pairs (d+2) + pairs (d+2)

theorem size_lower {x : Fin (d+2) → ℝ} {l : Shape (d+1)} {M ε s : ℝ}
    (hl : IsShape b a l) (hx : ∀ i, 0 < x i ∧ x i ≤ 1) (ho : Antitone x)
    (hM : 0 < M) (hs : 1 ≤ s) (he : 0 ≤ ε) (he1 : ε ≤ 1) (hg : Gap x s ε)
    (ht : M * weight x l s * H b a x ≤ value b a l x * s^(d+1)) :
    M * H b a x ≤ (coeff b a l:ℝ) * s^(cost d) := by
  have hx0 := fun i => (hx i).1
  have hp := H_pos b a x hx0
  have hs0 := zero_lt_one.trans_le hs
  have hl0 : 0 ≤ (coeff b a l:ℝ) := by exact_mod_cast coeff_nonneg hl
  have hC := crossBase_lower hx0 ho hs he he1 hg
  have hw : weight x l s * s^(2 * Blocks.count x) = gapProduct x l :=
    div_mul_cancel₀ _ (pow_pos hs0 _).ne'
  have hr : M * H b a x ≤ value b a l x * s^(d+1+2*Blocks.count x) := by
    calc
      _ ≤ M * H b a x * gapProduct x l :=
        le_mul_of_one_le_right (by positivity) (gapProduct_ge_one x l hl.1)
      _ = M * weight x l s * H b a x * s^(2*Blocks.count x) := by rw [← hw]; ring
      _ ≤ _ := by
        rw [pow_add, ← mul_assoc (value b a l x)]
        exact mul_le_mul_of_nonneg_right ht (pow_pos hs0 _).le
  calc
    _ ≤ crossBase x * s^pairs (d+2) * (value b a l x * s^(d+1+2*Blocks.count x)) :=
      hr.trans (le_mul_of_one_le_left ((mul_pos hM hp).le.trans hr) hC)
    _ = crossBase x * value b a l x * s^(d+1+2*Blocks.count x+pairs (d+2)) := by
      rw [pow_add]
      ring
    _ ≤ _ := by
      rw [value_eq hx0 ho hl]
      exact mul_le_mul (mul_le_of_le_one_left hl0 (mon_le_one l hx))
        (pow_le_pow_right₀ hs (by unfold cost; have := Blocks.count_le x; omega))
        (pow_pos hs0 _).le hl0

theorem large_gain (d A P : ℕ) {M k : ℝ} (hM : 0 < M) (hk : 0 < k) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → 1 ≤ a → (2*P+4)*a ≤ b → b ≤ A*a →
      ∀ Y : ℝ, 0 ≤ Y → M * (k*a)^(b-a) ≤ Y * scale d b a ^ cost d →
        (a:ℝ)^(P*a) < Y := by
  obtain ⟨N,hN⟩ := growth P (2*cost d) ((((A:ℝ)+1)^cost d) / M) k hk
  refine ⟨N,?_⟩
  intro a b ha ha1 hb hba Y hY h
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr ha1
  have hv : Real.sqrt b ≤ ((A:ℝ)+1) * a := by
    refine Real.sqrt_le_iff.mpr ⟨by positivity, ?_⟩
    have hh : (b:ℝ) ≤ ((A:ℝ)+1) * a := by
      exact_mod_cast hba.trans (Nat.mul_le_mul_right _ (Nat.le_succ A))
    exact hh.trans (le_self_pow₀ (one_le_mul_of_one_le_of_one_le
      (le_add_of_nonneg_left (Nat.cast_nonneg _)) (Nat.one_le_cast.mpr ha1)) (by decide : 2 ≠ 0))
  have hs : scale d b a ≤ ((A:ℝ)+1) * (a:ℝ)^2 := by
    have hw : (width d a:ℝ) ≤ a := Nat.cast_le.mpr (Nat.div_le_self _ _)
    exact (mul_le_mul hw hv (Real.sqrt_nonneg _) (by positivity)).trans_eq (by ring)
  have h' := mul_lt_mul_of_pos_left (hN a b ha hb) hM
  have hu := h.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀
    (by unfold scale; positivity) hs (cost d)) hY)
  apply (mul_lt_mul_iff_left₀ (show 0 < (((A:ℝ)+1)*(a:ℝ)^2)^cost d by positivity)).mp
  refine lt_of_eq_of_lt ?_ (h'.trans_le hu)
  rw [mul_pow, ← pow_mul (a:ℝ) 2 (cost d)]
  field_simp

end
end FixedRank.Abundance
