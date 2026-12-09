import Concentration.BetaBounds
import Concentration.LineMass
import Concentration.Cut
import Concentration.Plethysm

/-! Uniform comparison of ordinary complete homogeneous characters on
positive diagonals with a bounded transverse radius and a marked unit
line. The comparison is at the character value, before signed extraction. -/
namespace FixedRank.Concentration
open Filter Real Finset
open scoped Topology
noncomputable section

def lineEpsilon (d : ℕ) (p c v : ℝ) : ℝ := c / (2*(1 + (1/(1-p))^d) + 1/v)

theorem lineEpsilon_pos (d : ℕ) {p c v : ℝ} (hp : p < 1) (hc : 0 < c) (hv : 0 < v) :
    0 < lineEpsilon d p c v := by
  have h1 : 0 < 1-p := sub_pos.mpr hp
  unfold lineEpsilon
  positivity

private theorem tail_power {ε p : ℝ} {a h : ℕ} (hp : 0 < p) (hp1 : p < 1)
    (hh : ε * a / 64 ≤ (h : ℝ)) :
    p^h ≤ exp (-(-(ε/64 * log p)) * a) := by
  calc
    _ = exp ((h : ℝ) * log p) := by rw [Real.exp_nat_mul, Real.exp_log hp]
    _ ≤ exp ((ε * a / 64) * log p) :=
      Real.exp_le_exp.mpr (mul_le_mul_of_nonpos_right hh (Real.log_neg hp hp1).le)
    _ = _ := congrArg exp (by ring)

private theorem ordinary_card_bound {g a : ℕ} (d : ℕ) (hg : g ≤ a^2) :
    Fintype.card (Cells g (@betaDegree d g)) ≤ (a+1)^(2*(d+1)) := by
  have hb : g+1 ≤ (a+1)^2 := by
    calc
      g+1 ≤ a^2+1 := Nat.add_le_add_right hg 1
      _ ≤ _ := by rw [show (a+1)^2 = a^2+1+2*a by ring]; omega
  exact (cells_card_le d g).trans ((Nat.pow_le_pow_left hb (d+1)).trans_eq
    (Nat.pow_mul (a+1) 2 (d+1)).symm)

theorem ordinary_retained_eventually (d : ℕ) {p c v η : ℝ}
    (hp : 0 < p) (hp1 : p < 1) (hc : 0 < c) (hv : 0 < v) (hη : 0 < η) :
    ∀ᶠ a : ℕ in atTop, ∀ (D : ℕ) (q : ℝ) (y : Fin d → ℝ) (u : Beta d (a+D)),
      a+D ≤ a^2 → 0 < q → q ≤ 1 → v ≤ q^a →
      (∀ j, 0 ≤ y j ∧ y j ≤ p^2) → betaDegree u = 1 → c ≤ betaAmp y u →
      1-η ≤ retainedFraction (a+D) a ⌊lineEpsilon d p c v * a / 32⌋₊
        q (betaAmp y) betaDegree u := by
  let ε := lineEpsilon d p c v
  let M := (1/(1-p))^d
  let C := -(ε/64 * log p)
  have hε : 0 < ε := lineEpsilon_pos d hp1 hc hv
  have hM : 0 ≤ M := pow_nonneg (one_div_nonneg.mpr (sub_nonneg.mpr hp1.le)) _
  have hC : 0 < C := neg_pos.mpr (mul_neg_of_pos_of_neg (by positivity) (Real.log_neg hp hp1))
  have hhalf : 0 < η/2 := by linarith
  have hLow := (polynomial_exp_zero (2*(d+1)+1)
    (show 0 < 3*ε/16 by positivity)).eventually (gt_mem_nhds hhalf)
  have hHighLim : Tendsto (fun a : ℕ => (((a : ℝ)+1)^2 * exp (-C*a)) * M)
      atTop (𝓝 0) := by
    simpa only [zero_mul] using (polynomial_exp_zero 2 hC).mul_const M
  have hHigh := hHighLim.eventually (gt_mem_nhds hhalf)
  filter_upwards [eventually_ge_atTop (1 : ℕ), cutoff_bounds hε, hLow, hHigh]
    with a ha hcut hA hB
  intro D q y u hg hq hq1 hpow hy hone hunit
  let g := a+D
  let h : ℕ := ⌊ε * a / 32⌋₊
  let w := cellWeight g q (betaAmp y) (@betaDegree d g)
  let z := tiltAt (origin g (@betaDegree d g)) w a
  let P := unitSet g (@betaDegree d g) u
  let T := highSet g (@betaDegree d g) (h+1)
  have hp2 : p^2 ≤ p := by rw [sq]; exact mul_le_of_le_one_right hp.le hp1.le
  have hy' j : 0 ≤ y j ∧ y j ≤ p := ⟨(hy j).1, (hy j).2.trans hp2⟩
  have hx (i : Beta d g) : 0 ≤ betaAmp y i ∧ betaAmp y i ≤ 1 :=
    ⟨prod_nonneg fun j _ => pow_nonneg (hy j).1 _,
     prod_le_one₀ (fun j _ => pow_nonneg (hy j).1 _)
       (fun j _ => pow_le_one₀ (hy j).1 ((hy' j).2.trans hp1.le))⟩
  have hw j : 0 ≤ w j ∧ w j ≤ 1 :=
    ⟨cellWeight_nonneg hq.le (fun i => (hx i).1) g _ j,
     cellWeight_le_one hq.le hq1 (fun i => (hx i).2) g _ j⟩
  have hz : z ≤ 1 := (tilt_spec _ w hw (weight_origin g q (betaAmp y) _) ha).2.1
  have hS : ε * a ≤ z * ∑ j ∈ P, w j :=
    unit_tilt_lower hq hq1 ha (Nat.le_add_right a D) (betaAmp y) hx betaDegree u hone
      (betaAmp_sum g hp.le hp1 y hy') hc hunit hv hpow
  have hlow : lowError z (∑ j ∈ P, w j) (Fintype.card (Cells g (@betaDegree d g))) a h < η/2 :=
    (lowError_decay (ordinary_card_bound d hg) hS hcut.1).trans_lt hA
  have hlowh : ε*(a : ℝ)/64 ≤ ((h+1 : ℕ) : ℝ) :=
    hcut.2.1.trans (by exact_mod_cast Nat.le_succ h)
  have hpH : p^(h+1) ≤ exp (-C * a) := tail_power hp hp1 hlowh
  have hsum := high_mass_cap hq hq1 hg (betaAmp y : Beta d g → ℝ) (fun i => (hx i).1)
    betaDegree (betaAmp_tail g (h+1) hp.le hp1 y hy)
  have hhigh : (∑ j ∈ T, w j) * z < η/2 := by
    apply lt_of_le_of_lt _ hB
    calc
      _ ≤ ∑ j ∈ T, w j := mul_le_of_le_one_right (sum_nonneg fun j _ => (hw j).1) hz
      _ ≤ ((a : ℝ)^2 + 1) * (p^(h+1) * M) := hsum
      _ = (((a : ℝ)^2 + 1) * p^(h+1)) * M := (mul_assoc _ _ _).symm
      _ ≤ _ := mul_le_mul_of_nonneg_right
        (mul_le_mul (show (a : ℝ)^2 + 1 ≤ ((a : ℝ)+1)^2 by nlinarith [(Nat.cast_nonneg a : (0 : ℝ) ≤ a)])
          hpH (pow_nonneg hp.le _) (by positivity)) hM
  change 1-η ≤ 1 - lowError z (∑ j ∈ P, w j) (Fintype.card (Cells g (@betaDegree d g))) a h -
    (∑ j ∈ T, w j)*z
  linarith only [hlow, hhigh]

theorem ordinary_character_eventually (d : ℕ) {p c v : ℝ}
    (hp : 0 < p) (hp1 : p < 1) (hc : 0 < c) (hv : 0 < v) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ η : ℝ, 0 < η →
      ∀ᶠ a : ℕ in atTop, ∀ (D : ℕ) (q : ℝ) (y : Fin d → ℝ) (u : Beta d (a+D)),
        a+D ≤ a^2 → 0 < q → q ≤ 1 → v ≤ q^a →
        (∀ j, 0 ≤ y j ∧ y j ≤ p^2) → betaDegree u = 1 → c ≤ betaAmp y u →
        (1-η) * exp (κ * (min D a : ℕ)) * charSum (@letterWeight d (a+D) q y) a ≤
          charSum (@letterWeight d a q y) (a+D) := by
  let ε := lineEpsilon d p c v
  let δ := (ε/64)^2
  have hε : 0 < ε := lineEpsilon_pos d hp1 hc hv
  have hδ : 0 < δ := by dsimp [δ]; positivity
  refine ⟨δ * v^4 / 6, by positivity, ?_⟩
  intro η hη
  let e := min η 1
  have he : 0 < e := lt_min hη zero_lt_one
  filter_upwards [eventually_ge_atTop (1 : ℕ), cutoff_bounds hε,
    ordinary_retained_eventually d hp hp1 hc hv he] with a ha hcut hret
  intro D q y u hg hq hq1 hpow hy hone hunit
  let h : ℕ := ⌊ε * a / 32⌋₊
  let R := retainedFraction (a+D) a h q (betaAmp y) betaDegree u
  have hr : 1-e ≤ R := hret D q y u hg hq hq1 hpow hy hone hunit
  have hR : 0 ≤ R := (sub_nonneg.mpr (min_le_right η 1)).trans hr
  have hηR : 1-η ≤ R := (sub_le_sub_left (min_le_left η 1) 1).trans hr
  have hq4 : v^4 ≤ q^(4*a) := by
    rw [Nat.mul_comm 4 a, pow_mul]
    exact pow_le_pow_left₀ hv.le hpow 4
  have hex : exp ((δ*v^4/6) * (min D a : ℕ)) ≤ exp (δ*q^(4*a)*(min D a : ℕ)/6) := by
    apply Real.exp_le_exp.mpr
    rw [div_mul_eq_mul_div]
    exact div_le_div_of_nonneg_right
      (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hq4 hδ.le) (Nat.cast_nonneg _))
      (by norm_num)
  have hp2 : p^2 ≤ 1 := pow_le_one₀ hp.le hp1.le
  have hy1 j : 0 ≤ y j ∧ y j ≤ 1 := ⟨(hy j).1, (hy j).2.trans hp2⟩
  have hsource : 0 ≤ charSum (@letterWeight d (a+D) q y) a := by
    unfold charSum
    refine sum_nonneg fun s _ => Multiset.prod_map_nonneg fun j _ => ?_
    exact mul_nonneg (pow_nonneg hq.le _) (prod_nonneg fun i _ => pow_nonneg (hy i).1 _)
  have hm := (mul_le_mul_of_nonneg_right hηR (Real.exp_pos _).le).trans (mul_le_mul_of_nonneg_left hex hR)
  calc
    _ ≤ (R * exp (δ*q^(4*a)*(min D a : ℕ)/6)) * charSum (@letterWeight d (a+D) q y) a :=
      mul_le_mul_of_nonneg_right hm hsource
    _ = exp (δ*q^(4*a)*(min D a : ℕ)/6) * (R * charSum (@letterWeight d (a+D) q y) a) := by ring
    _ ≤ _ := ordinary_character_transfer hq hq1 ha y hy1 u hone hcut.2.2

/-- Every positive degree gap gives an exponential gain on these diagonals,
uniformly for all sufficiently large source degrees. -/
theorem ordinary_character_gain (d : ℕ) {p c v : ℝ}
    (hp : 0 < p) (hp1 : p < 1) (hc : 0 < c) (hv : 0 < v) :
    ∃ s : ℝ, 0 < s ∧ ∀ᶠ a : ℕ in atTop,
      ∀ (D : ℕ) (q : ℝ) (y : Fin d → ℝ) (u : Beta d (a+D)),
        0 < D → a+D ≤ a^2 → 0 < q → q ≤ 1 → v ≤ q^a →
        (∀ j, 0 ≤ y j ∧ y j ≤ p^2) → betaDegree u = 1 → c ≤ betaAmp y u →
        exp (s * (min D a : ℕ)) * charSum (@letterWeight d (a+D) q y) a ≤
          charSum (@letterWeight d a q y) (a+D) := by
  obtain ⟨κ, hκ, h⟩ := ordinary_character_eventually d hp hp1 hc hv
  have hη : 0 < 1 - exp (-κ/2) := sub_pos.mpr (Real.exp_lt_one_iff.mpr (by linarith))
  refine ⟨κ/2, by positivity, ?_⟩
  filter_upwards [eventually_ge_atTop (1 : ℕ), h _ hη] with a ha hA
  intro D q y u hD hg hq hq1 hvq hy hone hunit
  have hgain := hA D q y u hg hq hq1 hvq hy hone hunit
  rw [show 1 - (1 - exp (-κ/2)) = exp (-κ/2) by ring] at hgain
  have hn : (1 : ℝ) ≤ (min D a : ℕ) := by exact_mod_cast (le_min hD ha : 1 ≤ min D a)
  have he : exp (κ/2 * (min D a : ℕ)) ≤ exp (-κ/2) * exp (κ * (min D a : ℕ)) := by
    rw [← Real.exp_add, Real.exp_le_exp]
    linarith only [mul_le_mul_of_nonneg_left hn hκ.le]
  have hs : 0 ≤ charSum (@letterWeight d (a+D) q y) a := by
    unfold charSum
    refine sum_nonneg fun s _ => Multiset.prod_map_nonneg fun j _ => ?_
    exact mul_nonneg (pow_nonneg hq.le _) (prod_nonneg fun i _ => pow_nonneg (hy i).1 _)
  exact (mul_le_mul_of_nonneg_right he hs).trans hgain

end
end FixedRank.Concentration
