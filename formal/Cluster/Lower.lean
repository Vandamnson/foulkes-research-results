import Cluster.Factors
import Blocks.Model

/-! A uniform lower bound on the Gaussian determinant after removing
one shifted gap and two powers of the scale per internal pair. -/
namespace FixedRank.Cluster
open Finset Blocks Extraction Walls Weighted
noncomputable section
variable {n : ℕ} {D f F s : ℝ} {x m t : Fin n → ℝ} {l : Fin n → ℕ}

def floorConst (n : ℕ) (D f F : ℝ) : ℝ :=
  Real.exp (-(D^2)/(2*f)) ^ n * (Real.exp (-((2*D+n)/f)) / F) ^ pairs n

theorem floorConst_pos (n : ℕ) (D f : ℝ) {F : ℝ} (hF : 1 ≤ F) :
    0 < floorConst n D f F := by
  have hFp := zero_lt_one.trans_le hF
  unfold floorConst
  positivity

private theorem entry_floor (hf : 0 < f) (hs : 0 < s)
    (hd : ∀ i, |m i - (l i:ℝ)| ≤ D*s) (htlo : ∀ i, f*s^2 ≤ t i) (i : Fin n) :
    Real.exp (-(D^2)/(2*f)) ≤ entry (fun j => (l j:ℝ)) m t i i := by
  have ht : 0 < t i := lt_of_lt_of_le (by positivity) (htlo i)
  rw [entry, sub_add_cancel, Real.exp_le_exp, neg_div, neg_div]
  apply neg_le_neg
  calc
    _ ≤ (D*s)^2 / (2*t i) := by
      apply div_le_div_of_nonneg_right _ (by positivity)
      rw [← sq_abs, abs_sub_comm]
      exact pow_le_pow_left₀ (abs_nonneg _) (hd i) _
    _ ≤ (D*s)^2 / (2*(f*s^2)) :=
      div_le_div_of_nonneg_left (sq_nonneg _) (by positivity)
        (mul_le_mul_of_nonneg_left (htlo i) zero_le_two)
    _ = _ := by
      rw [mul_pow, ← mul_assoc, mul_div_mul_right _ _ (pow_ne_zero 2 hs.ne')]

private theorem penalty_floor (hD : 0 ≤ D) (hf : 0 < f) (hs : 1 ≤ s)
    (hl : Antitone l) (hm : ∀ i j, x i = x j → m i = m j)
    (hd : ∀ i, |m i - (l i:ℝ)| ≤ D*s) (htlo : ∀ i, f*s^2 ≤ t i)
    (hthi : ∀ i, t i ≤ F*s^2) {i j : Fin n} (hij : i < j) (he : x i = x j) :
    Real.exp (-((2*D+n)/f)) / F * (((wallIndex l j - wallIndex l i : ℕ):ℝ) / s^2) ≤
      penalty (fun k => (l k:ℝ)) t i j := by
  have hsp := zero_lt_one.trans_le hs
  have ht : 0 < t i := lt_of_lt_of_le (by positivity) (htlo i)
  have hl' : Antitone (fun k => (l k:ℝ)) := fun _ _ h => Nat.cast_le.mpr (hl h)
  have hg := gaussian_gap_pos hl' hij
  have heq : ((wallIndex l j - wallIndex l i : ℕ):ℝ) =
      gaussianGap (fun k => (l k:ℝ)) i j := by
    rw [gaussianGap, wallIndex_gap l hl hij, Nat.cast_add, Nat.cast_sub (hl hij.le),
      Nat.cast_sub (show i.val ≤ j.val from hij.le)]
  have hupper : gaussianGap (fun k => (l k:ℝ)) i j ≤ (2*D+n)*s := by
    have hi := (abs_le.mp (hd i)).1
    rw [hm i j he] at hi
    have hj := (abs_le.mp (hd j)).2
    have hjn : (j.val:ℝ) ≤ n := Nat.cast_le.mpr j.isLt.le
    have hn : (n:ℝ) ≤ n*s := le_mul_of_one_le_right (Nat.cast_nonneg _) hs
    unfold gaussianGap
    linarith only [hi, hj, hjn, hn, Nat.cast_nonneg (α := ℝ) i.val]
  have hb : gaussianGap (fun k => (l k:ℝ)) i j / t i ≤ (2*D+n)/f := by
    apply (div_le_iff₀ ht).mpr
    refine hupper.trans (le_trans ?_ (mul_le_mul_of_nonneg_left (htlo i) (by positivity)))
    rw [← mul_assoc, div_mul_cancel₀ _ hf.ne']
    exact mul_le_mul_of_nonneg_left (le_self_pow₀ hs (by decide)) (by positivity)
  rw [heq, penalty, div_mul_div_comm, mul_div_assoc]
  exact (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_left hg.le ht (hthi i))
    (Real.exp_pos _).le).trans (gaussian_factor_bounds (div_pos hg ht).le hb).1

private theorem weight_product (x : Fin n → ℝ) (l : Fin n → ℕ) (s J : ℝ) :
    J ^ Blocks.count x * weight x l s =
      ∏ p ∈ insideRoots x, J * (((wallIndex l p.1 - wallIndex l p.2 : ℕ):ℝ) / s^2) := by
  rw [prod_mul_distrib, prod_const, prod_div_distrib, prod_const, weight, gapProduct_eq,
    Blocks.count, pow_mul]

theorem mainTerm_floor (hD : 0 ≤ D) (hf : 0 < f) (hF : 1 ≤ F) (hs : 1 ≤ s)
    (hl : Antitone l) (hm : ∀ i j, x i = x j → m i = m j)
    (hd : ∀ i, |m i - (l i:ℝ)| ≤ D*s) (htlo : ∀ i, f*s^2 ≤ t i)
    (hthi : ∀ i, t i ≤ F*s^2) :
    floorConst n D f F * weight x l s ≤ mainTerm x (fun i => (l i:ℝ)) m t := by
  let J := Real.exp (-((2*D+n)/f)) / F
  have hsp := zero_lt_one.trans_le hs
  have hFp := zero_lt_one.trans_le hF
  have hJ : 0 < J := div_pos (Real.exp_pos _) hFp
  have hJ1 : J ≤ 1 := by
    unfold J
    apply (div_le_one hFp).mpr
    exact le_trans (Real.exp_le_one_iff.mpr (neg_nonpos.mpr (by positivity))) hF
  have ha : Real.exp (-(D^2)/(2*f)) ^ n ≤
      ∏ i, entry (fun j => (l j:ℝ)) m t i i := by
    calc
      _ = ∏ _i : Fin n, Real.exp (-(D^2)/(2*f)) := by
        rw [prod_const, card_univ, Fintype.card_fin]
      _ ≤ _ := prod_le_prod₀ (fun _ _ => (Real.exp_pos _).le)
        (fun i _ => entry_floor hf hsp hd htlo i)
  have hw : 0 < weight x l s := weight_pos hl hsp
  have hp : J ^ pairs n * weight x l s ≤
      ∏ p ∈ insideRoots x, penalty (fun i => (l i:ℝ)) t p.2 p.1 := by
    refine (mul_le_mul_of_nonneg_right
      (pow_le_pow_of_le_one hJ.le hJ1 (Blocks.count_le x)) hw.le).trans ?_
    rw [weight_product]
    refine prod_le_prod₀ (fun _ _ => mul_nonneg hJ.le
      (div_nonneg (Nat.cast_nonneg _) (sq_nonneg _))) ?_
    rintro ⟨j,i⟩ hp
    obtain ⟨hij,he⟩ := mem_insideRoots.mp hp
    exact penalty_floor hD hf hs hl hm hd htlo hthi hij he
  rw [insideRoots, prod_sigma] at hp
  rw [floorConst, mul_assoc, mainTerm]
  exact mul_le_mul ha hp (mul_nonneg (pow_nonneg hJ.le _) hw.le)
    ((pow_nonneg (Real.exp_pos _).le _).trans ha)

end
end FixedRank.Cluster

/-! Averaging the signed integrand over the permutations preserving
the radii leaves the coefficient unchanged. The positive normalization
from distinct radius classes is common to both plethysms. -/
namespace FixedRank.Cluster
open Blocks Coupling Extraction
open Conditioned (correction continuous_anchor signed_correction)
noncomputable section
variable {d a g : ℕ}

def integrand (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ) (θ : Fin (d+1) → ℝ) : ℂ :=
  tiltedCharacter a g x (Fin.cons 0 θ) * U x l θ

def value (a g : ℕ) (l : Shape (d+1)) (x : Fin (d+2) → ℝ) : ℝ :=
  (average (d+1) (integrand a g l x)).re

theorem signed_eq (x : Fin (d+2) → ℝ) (a g : ℕ) (l : Shape (d+1)) :
    (fun θ => signedFunction a g l x θ * correction (subgroup x) l (Fin.cons 0 θ)) =
      fun θ => (crossBase x : ℂ) * integrand a g l x θ := by
  funext θ
  let φ := (Fin.cons 0 θ : Fin (d+2) → ℝ)
  change tiltedCharacter a g x φ * weylFactor x φ * (phase φ l)⁻¹ *
    correction (subgroup x) l φ = _
  rw [weylFactor_split]
  unfold integrand U wall φ
  ring

theorem integrand_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (a g : ℕ) (l : Shape (d+1)) : Continuous (integrand a g l x) := by
  have hc : Continuous (tiltedCharacter a g x) := by
    unfold tiltedCharacter phase
    fun_prop
  exact (hc.comp continuous_anchor).mul (U_cont hx ho l)

theorem value_eq {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (_ho : Antitone x)
    {l : Shape (d+1)} (hl : IsShape a g l) :
    crossBase x * value a g l x = mon x l * (coeff a g l : ℝ) := by
  have h := (signed_correction hl x hx (subgroup x) (subgroup_nonempty x)
    (fun _ hπ => mem_subgroup.mp hπ)).trans (signed_integral hl x hx)
  rw [signed_eq x a g l, average_const_mul] at h
  have he := congrArg Complex.re h
  simpa only [Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero,
    ← Complex.ofReal_intCast, value] using he

theorem compare_values {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    {l : Shape (d+1)} (hl : IsShape a g l)
    (h : value a g l x < value g a l x) : coeff a g l < coeff g a l := by
  have ht : IsShape g a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a g)⟩
  have hv := mul_lt_mul_of_pos_left h (crossBase_pos hx ho)
  rw [value_eq hx ho hl, value_eq hx ho ht] at hv
  exact_mod_cast (mul_lt_mul_iff_right₀ (mon_pos x l hx)).mp hv

end
end FixedRank.Cluster
