import Window.Real
import Growth.Root
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Decision step for the window: real scalar comparison between the source
multiplicity `x` and the target multiplicity `y`. -/

namespace FixedRank.Window

theorem decide_window {x y U V S T p q D L R E G : ℝ}
    (hU : 0 < U) (hV : 0 < V) (hS : 0 < S) (hST : S ≤ T)
    (hp : 1 ≤ p) (hpq : p ≤ q) (hD : 0 < D)
    (hR : 0 < R) (hE : 0 < E)
    (ht : D * (L * G) ≤ S * (y / V) + D * E / q)
    (hs : T * (x / U) ≤ D * R + D * E / p)
    (hG : E + 2 ≤ L * G * p) (hgain : (R + E) * p * U ≤ V) :
    x < y := by
  have hT : 0 < T := lt_of_lt_of_le hS hST
  have hp0 : 0 < p := by linarith
  have hq0 : 0 < q := by linarith
  have hDE : 0 < D * E := mul_pos hD hE
  -- target side: 2 * D ≤ S * (y / V) * p
  have h1 : D * E / q * p ≤ D * E := by
    rw [div_mul_eq_mul_div, div_le_iff₀ hq0]
    exact mul_le_mul_of_nonneg_left hpq hDE.le
  have h2 : D * (E + 2) ≤ D * (L * G * p) := mul_le_mul_of_nonneg_left hG hD.le
  have h3 : D * (L * G) * p ≤ (S * (y / V) + D * E / q) * p :=
    mul_le_mul_of_nonneg_right ht hp0.le
  have hkey : 2 * D ≤ S * (y / V) * p := by
    have e1 : D * (L * G * p) = D * (L * G) * p := by ring
    have e2 : (S * (y / V) + D * E / q) * p = S * (y / V) * p + D * E / q * p := by ring
    have e3 : D * (E + 2) = D * E + 2 * D := by ring
    linarith
  have ha : 0 < y / V := by
    by_contra h
    have h' : y / V ≤ 0 := not_lt.mp h
    have hnn : 0 ≤ S * p * (-(y / V)) :=
      mul_nonneg (mul_nonneg hS.le hp0.le) (neg_nonneg.mpr h')
    have e : S * p * (-(y / V)) = -(S * (y / V) * p) := by ring
    linarith
  have hkeyT : 2 * D ≤ T * (y / V) * p := by
    have hle : S * (y / V) * p ≤ T * (y / V) * p :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hST ha.le) hp0.le
    linarith
  have hRU : 0 < (R + E) * U := mul_pos (add_pos hR hE) hU
  have h4 : 2 * D * ((R + E) * U) ≤ T * (y / V) * p * ((R + E) * U) :=
    mul_le_mul_of_nonneg_right hkeyT hRU.le
  have h5 : T * (y / V) * ((R + E) * p * U) ≤ T * (y / V) * V :=
    mul_le_mul_of_nonneg_left hgain (mul_pos hT ha).le
  have hV0 : V ≠ 0 := hV.ne'
  have hyV : T * (y / V) * V = T * y := by
    field_simp
  have e4 : T * (y / V) * p * ((R + E) * U) = T * (y / V) * ((R + E) * p * U) := by ring
  -- source side: T * (x / U) ≤ D * (R + E)
  have h6 : D * E / p ≤ D * E := div_le_self hDE.le hp
  have h7 : T * (x / U) ≤ D * (R + E) := by
    have e : D * (R + E) = D * R + D * E := by ring
    linarith
  have h8 : T * (x / U) * U ≤ D * (R + E) * U := mul_le_mul_of_nonneg_right h7 hU.le
  have hU0 : U ≠ 0 := hU.ne'
  have hxU : T * (x / U) * U = T * x := by
    field_simp
  have hlt : D * (R + E) * U < 2 * D * ((R + E) * U) := by
    have e : 2 * D * ((R + E) * U) = D * (R + E) * U + D * ((R + E) * U) := by ring
    have hpos : 0 < D * ((R + E) * U) := mul_pos hD hRU
    linarith
  have hTxy : T * x < T * y := by linarith
  by_contra hxy
  have hyx : y ≤ x := not_lt.mp hxy
  have hle : T * y ≤ T * x := mul_le_mul_of_nonneg_left hyx hT.le
  linarith

end FixedRank.Window

/-! The signed Gaussian comparison in the central region. A fixed
positive multiple of the inverse square root of the smaller degree
is enough for the target's normalized Gaussian density. -/
namespace FixedRank.Window
open Finset Weighted Extraction Decay Central Moments Walls
noncomputable section
variable {d a b g : ℕ}

def floorConst (d : ℕ) : ℝ := alpha d * Real.exp (-2) ^ pairs (d+2)

theorem floorConst_pos (d : ℕ) : 0 < floorConst d :=
  mul_pos (alpha_pos _) (pow_pos (Real.exp_pos _) _)

def density (a g : ℕ) (l : Shape (d+1)) : ℝ :=
  gaussShift (fun i => (l i : ℝ)) (centerRow d a g) (spread d a g) 1

theorem spread_large (a : ℕ) (hg : (d+2)^2 ≤ g) : ((a*g:ℕ):ℝ) ≤ spread d a g := by
  let n := ((d+2:ℕ):ℝ)
  have hn : 0 < n := by unfold n; positivity
  have hg' : n^2 ≤ (g:ℝ) := by unfold n; exact_mod_cast hg
  rw [Nat.cast_mul]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg _)
  change (g:ℝ) ≤ (g:ℝ) * (g+n) / (n*(n+1))
  rw [le_div_iff₀ (by positivity : 0 < n*(n+1))]
  exact mul_le_mul_of_nonneg_left (by linarith only [hg']) (Nat.cast_nonneg _)

theorem gap_bound {l : Shape (d+1)} (hl : IsShape a g l)
    (ha : 1 ≤ a) (hg : (d+2)^2 ≤ g) (i j : Fin (d+2)) :
    gaussianGap (fun k => (l k : ℝ)) i j ≤ 2 * spread d a g := by
  have h := spread_large a hg
  have h1 : l i ≤ a*g := (single_le_sum (f := l) (fun _ _ => Nat.zero_le _) (mem_univ i)).trans_eq hl.2
  have h2 : j.val ≤ a*g := j.isLt.le.trans
    ((Nat.le_self_pow (by decide : 2 ≠ 0) (d+2)).trans (hg.trans (Nat.le_mul_of_pos_left g ha)))
  have hi := (Nat.cast_le.mpr h1).trans h
  have hj := (Nat.cast_le.mpr h2).trans h
  unfold gaussianGap
  linarith only [hi, hj, Nat.cast_nonneg (α := ℝ) (l j), Nat.cast_nonneg (α := ℝ) i.val]

theorem prediction_bounds {l : Shape (d+1)} (hl : IsShape a g l)
    (ha : 1 ≤ a) (hg : (d+2)^2 ≤ g) :
    gaps (wallIndex l) * (floorConst d * density a g l) ≤ prediction a g l ∧
      prediction a g l ≤ gaps (wallIndex l) * alpha d := by
  have hg' := (Nat.le_self_pow (by decide : 2 ≠ 0) (d+2)).trans hg
  have ht := (Nat.cast_pos.mpr ha).trans_le (spread_lower a hg')
  have hρ : 0 < density a g l := Real.exp_pos _
  have hρ' : density a g l ≤ 1 := by
    unfold density gaussShift
    exact Real.exp_le_one_iff.mpr (div_nonpos_of_nonpos_of_nonneg
      (neg_nonpos.mpr (sum_nonneg fun _ _ => sq_nonneg _)) (by positivity))
  obtain ⟨lo,hi⟩ := normalized_product l hl.1 ht (B := 2) (fun i j _ => gap_bound hl ha hg i j)
  have hα := alpha_pos d
  have he : prediction a g l = (gaussianProduct (fun i => (l i : ℝ)) (spread d a g) *
      spread d a g ^ pairs (d+2)) * (alpha d * density a g l) := by
    unfold prediction gaussianCore density
    ring
  rw [he]
  constructor
  · apply le_trans _ (mul_le_mul_of_nonneg_right lo (mul_pos hα hρ).le)
    unfold floorConst
    exact le_of_eq (by ring)
  · exact mul_le_mul hi (mul_le_of_le_one_right hα.le hρ') (mul_pos hα hρ).le
      (Proxy.gapScale_pos l hl.1).le

theorem multiplier_order (d : ℕ) (hab : a ≤ b) :
    multiplier d b a ≤ multiplier d a b :=
  mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (Real.sqrt_nonneg _)
    (Real.sqrt_le_sqrt (variance_order hab)) _) (beta_pos d).le

end
end FixedRank.Window

namespace FixedRank.Window
open Finset Weighted Extraction Decay Central Moments Walls
noncomputable section

theorem density_comparison (d A : ℕ) (hd : 1 ≤ d) :
    ∃ K : ℝ, 0 < K ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ l : Shape (d+1), IsShape a b l → K ≤ density b a l * Real.sqrt a →
        coeff a b l < coeff b a l := by
  obtain ⟨E,hE,herr⟩ := approximation d A hd
  have hα := alpha_pos d
  have hL := floorConst_pos d
  obtain ⟨M,hgain⟩ := Growth.root_gain d A hd (add_pos hα hE)
  refine ⟨(E+2) / floorConst d, by positivity, max M (max (threshold d A) ((d+2)^2)), ?_⟩
  intro a b ha hab hb l hl hK
  obtain ⟨hM,hN⟩ := max_le_iff.mp ha
  obtain ⟨hth,hg⟩ := max_le_iff.mp hN
  have hA : 1 ≤ A := by
    by_contra! h
    have h0 : A = 0 := by omega
    rw [h0, zero_mul] at hb
    omega
  have ha' := (Nat.le_self_pow (by decide : 2 ≠ 0) (d+2)).trans hg
  have ha1 : 1 ≤ a := by omega
  have hb1 : 1 ≤ b := by omega
  have hab' := hab.le.trans (Nat.le_mul_of_pos_left b hA)
  have hl' : IsShape b a l := ⟨hl.1, hl.2.trans (Nat.mul_comm a b)⟩
  have ht := (prediction_bounds hl' hb1 hg).1
  have hs := (prediction_bounds hl ha1 (hg.trans hab.le)).2
  have h₁ := (abs_le.mp (herr b a hb1 hth hb hab' l hl')).1
  have h₂ := (abs_le.mp (herr a b ha1 (hth.trans hab.le) hab' hb l hl)).2
  have htarget : gaps (wallIndex l) * (floorConst d * density b a l) ≤
      multiplier d b a * normCoeff b a l + gaps (wallIndex l) * E / Real.sqrt b := by
    linarith only [ht,h₁]
  have hsource : multiplier d a b * normCoeff a b l ≤
      gaps (wallIndex l) * alpha d + gaps (wallIndex l) * E / Real.sqrt a := by
    linarith only [hs,h₂]
  have hρ : E + 2 ≤ floorConst d * density b a l * Real.sqrt a := by
    rw [mul_assoc, mul_comm (floorConst d)]
    exact (div_le_iff₀ hL).mp hK
  have hp : 1 ≤ Real.sqrt a := by
    simpa only [Real.sqrt_one] using Real.sqrt_le_sqrt (Nat.one_le_cast.mpr ha1 : (1:ℝ) ≤ a)
  have hres : (coeff a b l:ℝ) < (coeff b a l:ℝ) :=
    decide_window (Growth.dim_pos d a b) (Growth.dim_pos d b a)
      (multiplier_pos hb1 ha') (multiplier_order d hab.le)
      hp (Real.sqrt_le_sqrt (Nat.cast_le.mpr hab.le)) (Proxy.gapScale_pos _ hl.1)
      hα hE htarget hsource hρ (hgain a b hM hab hb)
  exact_mod_cast hres

end
end FixedRank.Window

/-! A growing window for strict Foulkes comparison. The squared distance
is measured from the actual rectangular center with the target contrast
variance. The degrees may differ by one. -/
namespace FixedRank.Window
open Finset Extraction

theorem density_of_log {t u z K : ℝ} (ht : 0 < t) (hu : 0 < u) (hK : 0 < K)
    (hz : z ≤ t * (Real.log u - 2 * Real.log K)) :
    K ≤ Real.exp (-z / (2*t)) * Real.sqrt u := by
  have hs : Real.sqrt u = Real.exp (Real.log u / 2) := by
    have he : Real.exp (Real.log u / 2)^2 = u := by
      rw [sq, ← Real.exp_add, add_halves, Real.exp_log hu]
    exact (congrArg Real.sqrt he.symm).trans (Real.sqrt_sq (Real.exp_pos _).le)
  rw [hs, ← Real.exp_add, ← Real.log_le_iff_le_exp hK, ← sub_le_iff_le_add,
    le_div_iff₀ (by positivity : 0 < 2*t)]
  linarith only [hz]

theorem logarithmic_window (d A : ℕ) (hd : 1 ≤ d) :
    ∃ B : ℝ, 0 ≤ B ∧ ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a < b → b ≤ A*a →
      ∀ l : Shape (d+1), IsShape a b l →
      (∑ i, ((l i:ℝ) - (b:ℝ)*a/((d+2:ℕ):ℝ))^2) ≤
        ((b:ℝ)*Moments.variance (d+2) a) * (Real.log a - B) →
      coeff a b l < coeff b a l := by
  obtain ⟨K,hK,N,hN⟩ := density_comparison d A hd
  refine ⟨max 0 (2 * Real.log K), le_max_left _ _, max N (d+2), ?_⟩
  intro a b ha hab hb l hl hw
  obtain ⟨haN,hda⟩ := max_le_iff.mp ha
  apply hN a b haN hab hb l hl
  have ha0 : 0 < (a:ℝ) := Nat.cast_pos.mpr (by omega)
  have ht : 0 < spread d b a :=
    (Nat.cast_pos.mpr (by omega : 0 < b)).trans_le (spread_lower b hda)
  have he : density b a l =
      Real.exp (-(∑ i, ((l i:ℝ) - centerRow d b a)^2) / (2*spread d b a)) := by
    simp only [density, gaussShift, Equiv.Perm.one_apply, sub_add_cancel]
  rw [he]
  exact density_of_log ht ha0 hK (hw.trans (mul_le_mul_of_nonneg_left
    (sub_le_sub_left (le_max_right _ _) _) ht.le))

end FixedRank.Window
