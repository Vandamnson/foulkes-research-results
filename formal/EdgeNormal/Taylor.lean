import Margin.Ternary
import Extraction.Rare


namespace FixedRank.EdgeNormal

theorem centered_taylor (w : ℝ → ℂ)
    (hw : ∀ t : ℝ, ‖w t - (1 + Complex.I * (t:ℂ) - (t:ℂ)^2/2)‖ ≤ 5*|t|^3)
    (hw1 : ∀ t : ℝ, ‖w t - 1‖ ≤ |t|)
    (m t : ℝ) (hm : 0 ≤ m)
    (hd : 1 ≤ ‖1 - (m:ℂ)*(w t - 1)‖) :
    ‖w (-m*t) / (1 - (m:ℂ)*(w t - 1)) - (1 - ((m:ℂ)*(1+m))*(t:ℂ)^2/2)‖
      ≤ 10*(m+m^2+m^3)*|t|^3 := by
  have hd0 : (1 - (m:ℂ)*(w t - 1)) ≠ 0 := by
    intro h
    rw [h, norm_zero] at hd
    norm_num at hd
  have hc : w (-m*t) / (1 - (m:ℂ)*(w t - 1)) * (1 - (m:ℂ)*(w t - 1)) = w (-m*t) := by
    exact div_mul_cancel₀ _ hd0
  have hX : w (-m*t) / (1 - (m:ℂ)*(w t - 1)) - (1 - ((m:ℂ)*(1+m))*(t:ℂ)^2/2)
      = ((w (-m*t) - (1 + Complex.I * ((-m*t:ℝ):ℂ) - ((-m*t:ℝ):ℂ)^2/2))
          + (m:ℂ) * (w t - (1 + Complex.I * (t:ℂ) - (t:ℂ)^2/2))
          - ((m*m*(1+m)*t^2/2 : ℝ) : ℂ) * (w t - 1)) / (1 - (m:ℂ)*(w t - 1)) := by
    rw [eq_div_iff hd0, sub_mul, hc]
    push_cast
    ring
  have e2b := hw (-m*t)
  have e1b := hw t
  have ab := hw1 t
  have hs : 0 ≤ |t| := abs_nonneg t
  have habs : |-m*t| = m*|t| := by
    rw [neg_mul, abs_neg, abs_mul, abs_of_nonneg hm]
  rw [habs] at e2b
  have hmn : ‖(m:ℂ)‖ = m := by
    exact Complex.norm_of_nonneg hm
  have h1m : 0 ≤ 1 + m := by linarith
  have hc0 : 0 ≤ m*m*(1+m)*t^2/2 :=
    div_nonneg (mul_nonneg (mul_nonneg (mul_nonneg hm hm) h1m) (sq_nonneg t)) (by norm_num)
  have hc0' : 0 ≤ m*m*(1+m)*|t|^2/2 :=
    div_nonneg (mul_nonneg (mul_nonneg (mul_nonneg hm hm) h1m) (pow_nonneg hs 2)) (by norm_num)
  have hcn : ‖((m*m*(1+m)*t^2/2 : ℝ) : ℂ)‖ = m*m*(1+m)*|t|^2/2 := by
    rw [Complex.norm_of_nonneg hc0, sq_abs]
  rw [hX, norm_div]
  refine le_trans (div_le_self (norm_nonneg _) hd) ?_
  refine le_trans (norm_sub_le _ _) ?_
  refine le_trans (add_le_add (norm_add_le _ _) le_rfl) ?_
  rw [norm_mul, norm_mul, hmn, hcn]
  nlinarith [e2b, e1b, ab, mul_le_mul_of_nonneg_left e1b hm,
    mul_le_mul_of_nonneg_left ab hc0',
    mul_nonneg hm (pow_nonneg hs 3),
    mul_nonneg (pow_nonneg hm 2) (pow_nonneg hs 3),
    mul_nonneg (pow_nonneg hm 3) (pow_nonneg hs 3)]

end FixedRank.EdgeNormal

namespace FixedRank.EdgeNormal

theorem exp_neg_sub_linear_bound (m t : ℝ) (hm : 0 ≤ m) :
    |Real.exp (-(m * (1 + m) * t ^ 2 / 2)) - (1 - m * (1 + m) * t ^ 2 / 2)|
      ≤ 4 * (m + m ^ 2 + m ^ 3) * |t| ^ 3 := by
  have hua : m * (1 + m) * t ^ 2 / 2 = m * (1 + m) * |t| ^ 2 / 2 := by rw [sq_abs]
  set u := m * (1 + m) * t ^ 2 / 2
  set a := |t|
  have ha0 : 0 ≤ a := abs_nonneg t
  have hu0 : 0 ≤ u := by rw [hua]; positivity
  have hepos : 0 < Real.exp (-u) := Real.exp_pos _
  -- lower bound: 1 - u ≤ exp(-u)
  have h1 : 1 - u ≤ Real.exp (-u) := by linarith [Real.add_one_le_exp (-u)]
  -- (1 + u) * exp(-u) ≤ 1
  have h2 : (1 + u) * Real.exp (-u) ≤ 1 := by
    have hA := Real.add_one_le_exp u
    have e : Real.exp u * Real.exp (-u) = 1 := by rw [← Real.exp_add]; simp
    nlinarith [mul_le_mul_of_nonneg_right hA hepos.le]
  have hf0 : 0 ≤ Real.exp (-u) - (1 - u) := by linarith
  -- f ≤ u²  (since (1+u) f ≤ u² and f ≤ (1+u) f)
  have hf2 : Real.exp (-u) - (1 - u) ≤ u ^ 2 := by
    nlinarith [mul_nonneg hu0 hf0]
  -- f ≤ u   (since exp(-u) ≤ 1)
  have hf1 : Real.exp (-u) - (1 - u) ≤ u := by
    have : Real.exp (-u) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    linarith
  rw [abs_of_nonneg hf0]
  have hm1 : 0 ≤ m * a ^ 3 := by positivity
  have hm2 : 0 ≤ m ^ 2 * a ^ 3 := by positivity
  have hm3 : 0 ≤ m ^ 3 * a ^ 3 := by positivity
  have hgoal : 4 * (m + m ^ 2 + m ^ 3) * a ^ 3
      = 4 * (m * a ^ 3) + 4 * (m ^ 2 * a ^ 3) + 4 * (m ^ 3 * a ^ 3) := by ring
  by_cases h : (1 + m) * a ≤ 1
  · -- small case: use u²
    have heq : u ^ 2 = m ^ 2 * (1 + m) * a ^ 3 * ((1 + m) * a) / 4 := by
      rw [hua]; ring
    have hP : 0 ≤ m ^ 2 * (1 + m) * a ^ 3 := by positivity
    have hle : m ^ 2 * (1 + m) * a ^ 3 * ((1 + m) * a) ≤ m ^ 2 * (1 + m) * a ^ 3 :=
      mul_le_of_le_one_right hP h
    have hexp : m ^ 2 * (1 + m) * a ^ 3 = m ^ 2 * a ^ 3 + m ^ 3 * a ^ 3 := by ring
    rw [hgoal]
    linarith
  · -- large case: use u
    have hk : 1 ≤ (1 + m) * a := (lt_of_not_ge h).le
    have hle : u ≤ u * ((1 + m) * a) := le_mul_of_one_le_right hu0 hk
    have heq : u * ((1 + m) * a)
        = (m * a ^ 3 + 2 * (m ^ 2 * a ^ 3) + m ^ 3 * a ^ 3) / 2 := by
      rw [hua]; ring
    rw [hgoal]
    linarith

end FixedRank.EdgeNormal

namespace FixedRank.EdgeNormal

theorem uniform {ρ : ℝ} (hr : 0 ≤ ρ) (hr1 : ρ < 1) : ∃ K : ℝ, 0 < K ∧ ∀ (n : ℕ) (p : ℕ → ℝ),
    (∀ j, 0 ≤ p j ∧ p j ≤ ρ ∧ p j ≤ ρ^j) →
    (∑ j ∈ Finset.range n, (let m := p j/(1-p j); (m+m^2+m^3)*(1+(j:ℝ))^3)) ≤ K := by
  have hρ1 : 0 < 1 - ρ := by linarith
  have hnorm : ‖ρ‖ < 1 := by rw [Real.norm_eq_abs, abs_of_nonneg hr]; exact hr1
  have hs : ∀ k : ℕ, Summable (fun n : ℕ => (n:ℝ)^k * ρ^n) :=
    fun k => summable_pow_mul_geometric_of_norm_lt_one k hnorm
  have hg : Summable (fun n : ℕ => (1+(n:ℝ))^3 * ρ^n) := by
    refine ((((hs 0).add ((hs 1).mul_left 3)).add ((hs 2).mul_left 3)).add (hs 3)).congr
      fun n => ?_
    ring
  obtain ⟨t, ht⟩ : ∃ t : ℝ, t = (1-ρ)⁻¹ := ⟨_, rfl⟩
  have ht0 : 0 ≤ t := by rw [ht]; exact inv_nonneg.mpr hρ1.le
  obtain ⟨A, hA⟩ : ∃ A : ℝ, A = t + t^2 + t^3 := ⟨_, rfl⟩
  have hA0 : 0 ≤ A := by
    rw [hA]; exact add_nonneg (add_nonneg ht0 (pow_nonneg ht0 2)) (pow_nonneg ht0 3)
  obtain ⟨S, hS⟩ : ∃ S : ℝ, S = ∑' j : ℕ, (1+(j:ℝ))^3 * ρ^j := ⟨_, rfl⟩
  have hS0 : 0 ≤ S := by
    rw [hS]; exact tsum_nonneg fun j => mul_nonneg (by positivity) (pow_nonneg hr j)
  refine ⟨A * S + 1, add_pos_of_nonneg_of_pos (mul_nonneg hA0 hS0) one_pos,
    fun n p hp => ?_⟩
  have key : ∀ j ∈ Finset.range n,
      (let m := p j/(1-p j); (m+m^2+m^3)*(1+(j:ℝ))^3) ≤ A * ((1+(j:ℝ))^3*ρ^j) := by
    intro j _
    obtain ⟨h0, h1, h2⟩ := hp j
    have hq : 0 < 1 - p j := by linarith
    have hm0 : 0 ≤ p j/(1-p j) := div_nonneg h0 hq.le
    have hx0 : 0 ≤ ρ^j := pow_nonneg hr j
    have hx1 : ρ^j ≤ 1 := pow_le_one₀ hr hr1.le
    have hmt : p j/(1-p j) ≤ ρ^j * t := by
      rw [ht, ← div_eq_mul_inv]; exact div_le_div₀ hx0 h2 hρ1 (by linarith)
    have hm2 : (p j/(1-p j))^2 ≤ ρ^j * t^2 := calc
      (p j/(1-p j))^2 ≤ (ρ^j*t)^2 := pow_le_pow_left₀ hm0 hmt 2
      _ = ρ^j * (ρ^j*t^2) := by ring
      _ ≤ ρ^j*t^2 := mul_le_of_le_one_left (mul_nonneg hx0 (pow_nonneg ht0 2)) hx1
    have hm3 : (p j/(1-p j))^3 ≤ ρ^j * t^3 := calc
      (p j/(1-p j))^3 ≤ (ρ^j*t)^3 := pow_le_pow_left₀ hm0 hmt 3
      _ = (ρ^j)^2 * (ρ^j*t^3) := by ring
      _ ≤ ρ^j*t^3 :=
        mul_le_of_le_one_left (mul_nonneg hx0 (pow_nonneg ht0 3)) (pow_le_one₀ hx0 hx1)
    show (p j/(1-p j) + (p j/(1-p j))^2 + (p j/(1-p j))^3)*(1+(j:ℝ))^3 ≤ _
    rw [hA]
    have hj : (0:ℝ) ≤ (1+(j:ℝ))^3 := by positivity
    calc (p j/(1-p j) + (p j/(1-p j))^2 + (p j/(1-p j))^3)*(1+(j:ℝ))^3
        ≤ (ρ^j*t + ρ^j*t^2 + ρ^j*t^3)*(1+(j:ℝ))^3 :=
          mul_le_mul_of_nonneg_right (by linarith) hj
      _ = _ := by ring
  calc _ ≤ ∑ j ∈ Finset.range n, A * ((1+(j:ℝ))^3*ρ^j) := Finset.sum_le_sum key
    _ = A * ∑ j ∈ Finset.range n, (1+(j:ℝ))^3*ρ^j := by rw [Finset.mul_sum]
    _ ≤ A * S := by
      rw [hS]
      exact mul_le_mul_of_nonneg_left
        (hg.sum_le_tsum _ fun j _ => mul_nonneg (by positivity) (pow_nonneg hr j)) hA0
    _ ≤ A * S + 1 := by linarith

end FixedRank.EdgeNormal
