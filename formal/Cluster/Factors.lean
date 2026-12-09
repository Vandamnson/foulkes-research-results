import Blocks.Alternants
import Separated.Framework

/-! Keep one shifted row gap per internal pair and two inverse powers
of the angular scale. The remaining polynomial depends only on rank. -/
namespace FixedRank.Cluster
open Blocks Weighted TiltIntegral Decay
noncomputable section
variable {n d : ℕ}

def weight (x : Fin n → ℝ) (l : Fin n → ℕ) (s : ℝ) : ℝ :=
  gapProduct x l / s ^ (2 * Blocks.count x)

theorem weight_pos {x : Fin n → ℝ} {l : Fin n → ℕ} {s : ℝ}
    (hl : Antitone l) (hs : 0 < s) : 0 < weight x l s :=
  div_pos (zero_lt_one.trans_le (gapProduct_ge_one x l hl)) (pow_pos hs _)

private theorem scaled_power (s r : ℝ) {k m : ℕ} (hk : k ≤ m) :
    ((2*r)^k)^2 * s^(2*k) ≤ 4^m * poly m (s*r) := by
  calc
    _ = (4 * (s*r)^2)^k := by
      rw [← pow_mul, Nat.mul_comm k 2, ← mul_pow, pow_mul]
      congr 1
      ring
    _ ≤ (4 * (1 + (s*r)^2))^k := pow_le_pow_left₀ (by positivity)
      (mul_le_mul_of_nonneg_left (le_add_of_nonneg_left zero_le_one) (by norm_num)) _
    _ ≤ (4 * (1 + (s*r)^2))^m := pow_le_pow_right₀
      (one_le_mul_of_one_le_of_one_le (by norm_num) (le_add_of_nonneg_right (sq_nonneg _))) hk
    _ = _ := by rw [poly, mul_pow]

theorem wall_bound {x : Fin (d+2) → ℝ} {l : Shape (d+1)} {s : ℝ}
    (hx : ∀ i, 0 < x i) (hl : Antitone l) (hs : 0 < s) (θ : Fin (d+1) → ℝ) :
    ‖Blocks.wall x l (Fin.cons 0 θ)‖ ≤
      4^(pairs (d+2)) * weight x l s * poly (pairs (d+2)) (s * radius θ) := by
  have hp : 0 < gapProduct x l := zero_lt_one.trans_le (gapProduct_ge_one x l hl)
  have hc : ((subgroup x).card : ℝ)⁻¹ ≤ 1 :=
    inv_le_one_of_one_le₀ (Nat.one_le_cast.mpr (Finset.card_pos.mpr (subgroup_nonempty x)))
  have hw : weight x l s * s^(2 * Blocks.count x) = gapProduct x l :=
    div_mul_cancel₀ _ (pow_pos hs _).ne'
  rw [Blocks.wall, mul_right_comm, norm_mul, norm_inv, Conditioned.phase_norm, inv_one, mul_one]
  refine (double_bound x hx l hl _).trans ?_
  refine (mul_le_mul (mul_le_of_le_one_left hp.le hc)
    (pow_le_pow_left₀ (angular_nonneg _ _) (Blocks.angular_radius x θ) 2)
    (sq_nonneg _) hp.le).trans ?_
  apply le_of_mul_le_mul_right _ (pow_pos hs (2 * Blocks.count x))
  rw [mul_assoc (gapProduct x l)]
  refine (mul_le_mul_of_nonneg_left (scaled_power s (radius θ) (Blocks.count_le x)) hp.le).trans ?_
  rw [← hw]
  exact le_of_eq (by ring)

end
end FixedRank.Cluster

/-! Only pairs of distinct radii require a separation estimate.
The normalized cross product remains controlled when some or all
radii coincide. -/
namespace FixedRank.Cluster
open Finset Blocks Conditioned Extraction Weighted TiltIntegral
open Separated (multiplier)
noncomputable section
variable {n d : ℕ}

def Gap (x : Fin n → ℝ) (s ε : ℝ) : Prop :=
  ∀ i j, i < j → x i ≠ x j → 2 ≤ ε * s * (1 - x j / x i)

theorem multiplier_norm {x : Fin n → ℝ} (hx : ∀ i, 0 < x i)
    (φ : Fin n → ℝ) {i j : Fin n} (hji : x j < x i) :
    ‖multiplier x φ ⟨j,i⟩ - 1‖ ≤ |φ j - φ i| / (1 - x j / x i) := by
  have hp := sub_pos.mpr ((div_lt_one (hx i)).mpr hji)
  have hi : wave (φ i) ≠ 0 := Complex.exp_ne_zero _
  have hn : (x i : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr (hx i).ne'
  have he : multiplier x φ ⟨j,i⟩ - 1 =
      ((x j / x i : ℝ):ℂ) * ((wave (φ i) - wave (φ j)) / wave (φ i)) / ↑(1 - x j / x i) := by
    change (1 - (x j : ℂ) * wave (φ j) / ((x i : ℂ) * wave (φ i))) /
      ↑(1 - x j / x i) - 1 = _
    rw [div_sub_one (Complex.ofReal_ne_zero.mpr hp.ne')]
    congr 1
    push_cast
    field_simp
    ring
  rw [he, norm_div, norm_mul, norm_div, wave_norm, div_one,
    Complex.norm_of_nonneg hp.le, Complex.norm_of_nonneg (div_pos (hx j) (hx i)).le, norm_sub_rev]
  exact div_le_div_of_nonneg_right
    ((mul_le_of_le_one_left (norm_nonneg _) ((div_lt_one (hx i)).mpr hji).le).trans
      (Walls.chord_le _ _)) hp.le

theorem crossPerturb_bounds {x : Fin n → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    {s ε t : ℝ} (hs : 0 ≤ s) (he : 0 ≤ ε) (hg : Gap x s ε)
    (ht : 0 ≤ t) (φ : Fin n → ℝ) (hφ : ∀ i, |φ i| ≤ t) :
    ‖crossPerturb x φ‖ ≤ (1 + ε * (s*t))^pairs n ∧
    ‖crossPerturb x φ - 1‖ ≤ (pairs n:ℝ) * (ε * (s*t)) * (1 + ε * (s*t))^pairs n := by
  have h (p : Σ _ : Fin n, Fin n) (hp : p ∈ crossRoots x) :
      ‖multiplier x φ p - 1‖ ≤ ε * (s*t) := by
    obtain ⟨j,i⟩ := p
    obtain ⟨hij,hne⟩ := mem_crossRoots.mp hp
    have hji : x j < x i := lt_of_le_of_ne (ho hij.le) hne.symm
    refine (multiplier_norm hx φ hji).trans ?_
    rw [div_le_iff₀ (sub_pos.mpr ((div_lt_one (hx i)).mpr hji))]
    calc
      _ ≤ t+t := (abs_sub _ _).trans (add_le_add (hφ j) (hφ i))
      _ = 2*t := (two_mul t).symm
      _ ≤ ε*s*(1 - x j / x i)*t := mul_le_mul_of_nonneg_right (hg i j hij hne) ht
      _ = _ := by ring
  have hd : 0 ≤ ε * (s*t) := mul_nonneg he (mul_nonneg hs ht)
  have hp := pow_le_pow_right₀ (le_add_of_nonneg_right hd : 1 ≤ 1 + ε * (s*t))
    (card_crossRoots_le x)
  have hc : ((crossRoots x).card : ℝ) ≤ (pairs n : ℝ) := by exact_mod_cast card_crossRoots_le x
  refine ⟨(product_bound _ _ hd h).trans hp, (product_error _ _ hd h).trans ?_⟩
  exact mul_le_mul (mul_le_mul_of_nonneg_right hc hd) hp
    (pow_nonneg (add_nonneg zero_le_one hd) _) (mul_nonneg (Nat.cast_nonneg _) hd)

theorem crossPerturb_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) :
    Continuous (fun θ : Fin (d+1) → ℝ => crossPerturb x (Fin.cons 0 θ)) := by
  have h (i : Fin (d+2)) :
      Continuous (fun θ : Fin (d+1) → ℝ => torusPoint x (Fin.cons 0 θ) i) :=
    continuous_const.mul (wave_continuous.comp ((continuous_apply i).comp continuous_anchor))
  unfold crossPerturb
  refine continuous_finsetProd _ fun p _ => ?_
  unfold multiplier
  refine (continuous_const.sub ((h p.1).div (h p.2) ?_)).div_const _
  intro θ
  exact mul_ne_zero (Complex.ofReal_ne_zero.mpr (hx _).ne') (Complex.exp_ne_zero _)

end
end FixedRank.Cluster

/-! The wall factors provide two small angular differences per internal
pair. The normalized factors for distinct radii contribute one extra
power of the scaled angle in the error term. -/
namespace FixedRank.Cluster
open Blocks Decay Weighted TiltIntegral
open Separated (amp drift)
noncomputable section
variable {d a g : ℕ}

def U (x : Fin (d+2) → ℝ) (l : Shape (d+1)) (θ : Fin (d+1) → ℝ) : ℂ :=
  wall x l (Fin.cons 0 θ) * crossPerturb x (Fin.cons 0 θ)

def V (x : Fin (d+2) → ℝ) (l : Shape (d+1)) (θ : Fin (d+1) → ℝ) : ℂ :=
  wall x l (Fin.cons 0 θ) * (crossPerturb x (Fin.cons 0 θ) - 1)

theorem U_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (l : Shape (d+1)) : Continuous (U x l) :=
  ((wall_continuous x hx ho l).comp Conditioned.continuous_anchor).mul (crossPerturb_cont hx)

theorem V_cont {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i) (ho : Antitone x)
    (l : Shape (d+1)) : Continuous (V x l) :=
  ((wall_continuous x hx ho l).comp Conditioned.continuous_anchor).mul
    ((crossPerturb_cont hx).sub continuous_const)

private theorem cross_scaled {x : Fin (d+2) → ℝ} (hx : ∀ i, 0 < x i)
    (ho : Antitone x) {s ε : ℝ} (hs : 0 < s) (he : 0 ≤ ε) (he1 : ε ≤ 1)
    (hg : Gap x s ε) (θ : Fin (d+1) → ℝ) :
    ‖crossPerturb x (Fin.cons 0 θ)‖ ≤ amp d * poly (pairs (d+2)) (s * radius θ) ∧
    ‖crossPerturb x (Fin.cons 0 θ) - 1‖ ≤
      ε * drift d * poly (1+pairs (d+2)) (s * radius θ) := by
  let y := s * radius θ
  have hy : 0 ≤ y := mul_nonneg hs.le (radius_nonneg θ)
  have hφ (i : Fin (d+2)) : |(Fin.cons 0 θ : Fin (d+2) → ℝ) i| ≤ radius θ := by
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa only [Fin.cons_zero, abs_zero] using radius_nonneg θ
    · simpa only [Fin.cons_succ] using radius_le θ j
  obtain ⟨h₁,h₂⟩ := crossPerturb_bounds hx ho hs.le he hg (radius_nonneg θ) _ hφ
  have hbase : 1 + ε*y ≤ 2 * (1+y^2) := by
    have ht := mul_le_of_le_one_left hy he1
    nlinarith [sq_nonneg (y-1)]
  have hp : (1 + ε*y)^pairs (d+2) ≤ amp d * poly (pairs (d+2)) y := by
    unfold amp poly
    rw [← mul_pow]
    exact pow_le_pow_left₀ (by positivity) hbase _
  refine ⟨h₁.trans hp, h₂.trans ?_⟩
  change (pairs (d+2):ℝ) * (ε*y) * (1 + ε*y)^pairs (d+2) ≤
    ε * drift d * poly (1+pairs (d+2)) y
  rw [poly_add, drift]
  refine (mul_le_mul (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (poly_one y) he) (Nat.cast_nonneg _)) hp (by positivity)
      (mul_nonneg (Nat.cast_nonneg _) (mul_nonneg he (poly_nonneg _ _)))).trans ?_
  exact le_of_eq (by ring)

theorem controlled {x : Fin (d+2) → ℝ} {l : Shape (d+1)} (hx : ∀ i, 0 < x i)
    (ho : Antitone x) (hl : Antitone l) (hs : 0 < scale d a g)
    {ε : ℝ} (he : 0 ≤ ε) (he1 : ε ≤ 1) (hg : Gap x (scale d a g) ε) :
    Controlled a g (2 * pairs (d+2))
      (weight x l (scale d a g) * 4^pairs (d+2) * amp d) (U x l) ∧
    Controlled a g (1 + 2 * pairs (d+2))
      (ε * weight x l (scale d a g) * 4^pairs (d+2) * drift d) (V x l) := by
  constructor
  · intro θ _
    have hw := wall_bound hx hl hs θ
    have hu := (cross_scaled hx ho hs he he1 hg θ).1
    rw [U, norm_mul, two_mul, poly_add]
    refine (mul_le_mul hw hu (norm_nonneg _) ((norm_nonneg _).trans hw)).trans ?_
    exact le_of_eq (by ring)
  · intro θ _
    have hw := wall_bound hx hl hs θ
    have hv := (cross_scaled hx ho hs he he1 hg θ).2
    rw [V, norm_mul, two_mul, poly_add, poly_add]
    refine (mul_le_mul hw hv (norm_nonneg _) ((norm_nonneg _).trans hw)).trans ?_
    exact le_of_eq (by rw [poly_add]; ring)

end
end FixedRank.Cluster
