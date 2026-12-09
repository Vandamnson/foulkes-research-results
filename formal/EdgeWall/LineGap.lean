import EdgeNormal.Joint

namespace FixedRank.EdgeWall

theorem line {q u ρ : ℝ} (hq : 0 < q) (hq1 : q ≤ 1) (hu : 0 ≤ u) (huρ : u ≤ ρ) (hr : ρ < 1)
    (n : ℕ) :
    (∑ i ∈ Finset.range (n+1), ((n:ℝ)-2*(i:ℝ)) * (q^i*u / (1-q^i*u)))
      ≤ ((n:ℝ)+1) * (n:ℝ)^2 * (1-q)*u / (1-ρ)^2 := by
  -- Bernoulli inequality by induction
  have bern : ∀ k : ℕ, 1 - (k:ℝ)*(1-q) ≤ q^k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ]
      push_cast
      have hk : (0:ℝ) ≤ k := Nat.cast_nonneg k
      nlinarith [mul_nonneg (sub_nonneg.2 ih) hq.le, mul_nonneg hk (mul_self_nonneg (1-q))]
  -- vanishing sum of n - 2i
  have hsum : ∀ m : ℕ, ∑ i ∈ Finset.range m, ((n:ℝ) - 2*(i:ℝ))
      = (m:ℝ)*n - (m:ℝ)*((m:ℝ)-1) := by
    intro m
    induction m with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ, ih]
      push_cast
      ring
  have h0 : ∑ i ∈ Finset.range (n+1), ((n:ℝ) - 2*(i:ℝ)) = 0 := by
    rw [hsum]
    push_cast
    ring
  -- subtract the constant u/(1-u)
  have hdecomp : ∑ i ∈ Finset.range (n+1), ((n:ℝ)-2*(i:ℝ)) * (q^i*u / (1-q^i*u))
      = ∑ i ∈ Finset.range (n+1), ((n:ℝ)-2*(i:ℝ)) * (q^i*u / (1-q^i*u) - u/(1-u)) := by
    have h2 : ∑ i ∈ Finset.range (n+1), ((n:ℝ)-2*(i:ℝ)) * (q^i*u / (1-q^i*u) - u/(1-u))
        = ∑ i ∈ Finset.range (n+1), ((n:ℝ)-2*(i:ℝ)) * (q^i*u / (1-q^i*u))
          - (∑ i ∈ Finset.range (n+1), ((n:ℝ)-2*(i:ℝ))) * (u/(1-u)) := by
      rw [Finset.sum_mul, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl ?_
      intro i _
      ring
    rw [h2, h0]
    ring
  rw [hdecomp]
  have hρ : 0 < 1 - ρ := by linarith
  have hD : 0 < (1-ρ)^2 := by positivity
  have hK0 : 0 ≤ (1-q)*u/(1-ρ)^2 := div_nonneg (mul_nonneg (by linarith) hu) hD.le
  have hn0 : (0:ℝ) ≤ n := Nat.cast_nonneg n
  calc _ ≤ ∑ i ∈ Finset.range (n+1), (n:ℝ)^2 * ((1-q)*u/(1-ρ)^2) := by
        apply Finset.sum_le_sum
        intro i hi
        have hin' : i ≤ n := by
          have := Finset.mem_range.1 hi
          omega
        have hin : (i:ℝ) ≤ n := by exact_mod_cast hin'
        have hqi1 : q^i ≤ 1 := pow_le_one₀ hq.le hq1
        have hau : q^i*u ≤ u := by nlinarith [mul_nonneg (sub_nonneg.2 hqi1) hu]
        have h1a : 1 - ρ ≤ 1 - q^i*u := by linarith
        have h1u : 1 - ρ ≤ 1 - u := by linarith
        have hApos : 0 < 1 - q^i*u := by linarith
        have hUpos : 0 < 1 - u := by linarith
        have hA : 1 - q^i*u ≠ 0 := hApos.ne'
        have hU : 1 - u ≠ 0 := hUpos.ne'
        have he_eq : q^i*u/(1-q^i*u) - u/(1-u)
            = -((u - q^i*u)/((1-q^i*u)*(1-u))) := by
          rw [div_sub_div _ _ hA hU, ← neg_div]
          congr 1
          ring
        have hPpos : 0 < (1-q^i*u)*(1-u) := mul_pos hApos hUpos
        have hP : (1-ρ)^2 ≤ (1-q^i*u)*(1-u) := by
          rw [sq]
          exact mul_le_mul h1a h1u hρ.le hApos.le
        have he0 : 0 ≤ (u - q^i*u)/((1-q^i*u)*(1-u)) := div_nonneg (by linarith) hPpos.le
        have heP : (u - q^i*u)/((1-q^i*u)*(1-u)) * ((1-q^i*u)*(1-u)) = u - q^i*u :=
          div_mul_cancel₀ _ hPpos.ne'
        have hK : (1-q)*u/(1-ρ)^2 * (1-ρ)^2 = (1-q)*u := div_mul_cancel₀ _ hD.ne'
        have hbern := bern i
        have hua : u - q^i*u ≤ (i:ℝ)*((1-q)*u) := by
          nlinarith [mul_le_mul_of_nonneg_right hbern hu]
        have hmul : (u - q^i*u)/((1-q^i*u)*(1-u)) * (1-ρ)^2
            ≤ ((i:ℝ) * ((1-q)*u/(1-ρ)^2)) * (1-ρ)^2 := by
          calc (u - q^i*u)/((1-q^i*u)*(1-u)) * (1-ρ)^2
              ≤ (u - q^i*u)/((1-q^i*u)*(1-u)) * ((1-q^i*u)*(1-u)) :=
                mul_le_mul_of_nonneg_left hP he0
            _ = u - q^i*u := heP
            _ ≤ (i:ℝ)*((1-q)*u) := hua
            _ = ((i:ℝ) * ((1-q)*u/(1-ρ)^2)) * (1-ρ)^2 := by rw [mul_assoc, hK]
        have he_le : (u - q^i*u)/((1-q^i*u)*(1-u)) ≤ (i:ℝ) * ((1-q)*u/(1-ρ)^2) := by
          exact (mul_le_mul_iff_left₀ hD).mp hmul
        rw [he_eq]
        nlinarith only [mul_nonneg (sub_nonneg.2 hin) he0,
          mul_le_mul_of_nonneg_left he_le hn0,
          mul_nonneg (mul_nonneg hn0 hK0) (sub_nonneg.2 hin)]
    _ = ((n:ℝ)+1) * (n:ℝ)^2 * (1-q)*u / (1-ρ)^2 := by
        rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
        push_cast
        ring

end FixedRank.EdgeWall
