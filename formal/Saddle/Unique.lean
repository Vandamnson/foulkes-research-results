import Saddle.Minimum

/-!
# Uniqueness of the saddle point via strict monotonicity

We give a direct, Hessian-free proof that the response map determines the
parameter vector, provided all costs are strictly positive and every pure
vertex is present.

* `cost c t k := ∑ i, c k i * t i`
* `occupation u := 1 / (Real.exp u - 1)`
* `response c t i := ∑ k, c k i * occupation (cost c t k)`

The key identity is

  `∑ i, (t i - s i) * (response c t i - response c s i)
     = ∑ k, (cost c t k - cost c s k) * (occupation (cost c t k) - occupation (cost c s k))`

and each summand on the right is `≤ 0` (strictly `< 0` when the costs differ),
because `occupation` is strictly antitone on `(0, ∞)`.
-/

noncomputable section

namespace FixedRank.Saddle

variable {n : ℕ} {K : Type*} [Fintype K]

/-- Bose–Einstein type occupation number. -/
def occupation (u : ℝ) : ℝ :=
  1 / (Real.exp u - 1)

/-- The response map. -/
def response (c : K → Fin n → ℝ) (t : Fin n → ℝ) (i : Fin n) : ℝ :=
  ∑ k, c k i * occupation (cost c t k)

/-! ### Strict antitonicity of `occupation` -/

/-- `occupation` is strictly antitone on the positive reals. -/
theorem occupation_strictAnti {u v : ℝ} (hu : 0 < u) (huv : u < v) :
    occupation v < occupation u := by
  have h1 : 0 < Real.exp u - 1 := by
    have h := Real.exp_lt_exp.mpr hu
    rw [Real.exp_zero] at h
    linarith
  have h2 : Real.exp u - 1 < Real.exp v - 1 := by
    have h := Real.exp_lt_exp.mpr huv
    linarith
  unfold occupation
  exact one_div_lt_one_div_of_lt h1 h2

/-- For positive, distinct arguments the monotonicity pairing is strictly negative. -/
theorem term_neg {a b : ℝ} (ha : 0 < a) (hb : 0 < b) (hab : a ≠ b) :
    (a - b) * (occupation a - occupation b) < 0 := by
  rcases lt_trichotomy a b with h | h | h
  · have hocc := occupation_strictAnti ha h
    exact mul_neg_of_neg_of_pos (by linarith) (by linarith)
  · exact absurd h hab
  · have hocc := occupation_strictAnti hb h
    exact mul_neg_of_pos_of_neg (by linarith) (by linarith)

/-- For positive arguments the monotonicity pairing is nonpositive. -/
theorem term_nonpos {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    (a - b) * (occupation a - occupation b) ≤ 0 := by
  by_cases hab : a = b
  · subst hab
    simp
  · exact (term_neg ha hb hab).le

/-! ### The pairing identity -/

/-- Difference of responses, written row by row. -/
theorem response_sub (c : K → Fin n → ℝ) (t s : Fin n → ℝ) (i : Fin n) :
    response c t i - response c s i =
      ∑ k, c k i * (occupation (cost c t k) - occupation (cost c s k)) := by
  unfold response
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun k _ => by ring

omit [Fintype K] in
/-- Difference of costs, written coordinate by coordinate. -/
theorem cost_sub (c : K → Fin n → ℝ) (t s : Fin n → ℝ) (k : K) :
    cost c t k - cost c s k = ∑ i, c k i * (t i - s i) := by
  unfold cost
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun i _ => by ring

/-- The pairing identity. -/
theorem pairing_identity (c : K → Fin n → ℝ) (t s : Fin n → ℝ) :
    ∑ i, (t i - s i) * (response c t i - response c s i) =
      ∑ k, (cost c t k - cost c s k) *
        (occupation (cost c t k) - occupation (cost c s k)) := by
  calc ∑ i, (t i - s i) * (response c t i - response c s i)
      = ∑ i, ∑ k, (t i - s i) *
          (c k i * (occupation (cost c t k) - occupation (cost c s k))) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [response_sub c t s i, Finset.mul_sum]
    _ = ∑ k, ∑ i, (t i - s i) *
          (c k i * (occupation (cost c t k) - occupation (cost c s k))) :=
        Finset.sum_comm
    _ = ∑ k, (cost c t k - cost c s k) *
          (occupation (cost c t k) - occupation (cost c s k)) := by
        refine Finset.sum_congr rfl fun k _ => ?_
        rw [cost_sub c t s k, Finset.sum_mul]
        exact Finset.sum_congr rfl fun i _ => by ring

/-! ### Sign of the pairing -/

/-- With strictly positive costs, the pairing is nonpositive. -/
theorem pairing_nonpos (c : K → Fin n → ℝ) (t s : Fin n → ℝ)
    (ht : ∀ k, 0 < cost c t k) (hs : ∀ k, 0 < cost c s k) :
    ∑ i, (t i - s i) * (response c t i - response c s i) ≤ 0 := by
  rw [pairing_identity c t s]
  exact Finset.sum_nonpos fun k _ => term_nonpos (ht k) (hs k)

/-- With strictly positive costs, the pairing is strictly negative as soon as
some cost differs. -/
theorem pairing_neg (c : K → Fin n → ℝ) (t s : Fin n → ℝ)
    (ht : ∀ k, 0 < cost c t k) (hs : ∀ k, 0 < cost c s k)
    (hdiff : ∃ k, cost c t k ≠ cost c s k) :
    ∑ i, (t i - s i) * (response c t i - response c s i) < 0 := by
  rw [pairing_identity c t s]
  obtain ⟨k, hk⟩ := hdiff
  calc ∑ j, (cost c t j - cost c s j) *
          (occupation (cost c t j) - occupation (cost c s j))
      < ∑ _j : K, (0 : ℝ) :=
        Finset.sum_lt_sum (fun j _ => term_nonpos (ht j) (hs j))
          ⟨k, Finset.mem_univ k, term_neg (ht k) (hs k) hk⟩
    _ = 0 := Finset.sum_const_zero

/-! ### Uniqueness -/

/-- Equal responses (with strictly positive costs) force equal costs. -/
theorem cost_eq_of_response_eq (c : K → Fin n → ℝ) (t s : Fin n → ℝ)
    (ht : ∀ k, 0 < cost c t k) (hs : ∀ k, 0 < cost c s k)
    (hr : ∀ i, response c t i = response c s i) (k : K) :
    cost c t k = cost c s k := by
  have hsum : ∑ j, (cost c t j - cost c s j) *
      (occupation (cost c t j) - occupation (cost c s j)) = 0 := by
    rw [← pairing_identity c t s]
    exact Finset.sum_eq_zero fun i _ => by rw [hr i, sub_self, mul_zero]
  have hzero :=
    (Finset.sum_eq_zero_iff_of_nonpos fun j _ => term_nonpos (ht j) (hs j)).mp
      hsum k (Finset.mem_univ k)
  by_contra hne
  exact (term_neg (ht k) (hs k) hne).ne hzero

/-- Equal responses force every pairing term to vanish. -/
theorem term_eq_zero_of_response_eq (c : K → Fin n → ℝ) (t s : Fin n → ℝ)
    (ht : ∀ k, 0 < cost c t k) (hs : ∀ k, 0 < cost c s k)
    (hr : ∀ i, response c t i = response c s i) (k : K) :
    (cost c t k - cost c s k) *
      (occupation (cost c t k) - occupation (cost c s k)) = 0 := by
  rw [cost_eq_of_response_eq c t s ht hs hr k, sub_self, zero_mul]

omit [Fintype K] in
/-- The cost of a pure-vertex row picks out a single coordinate. -/
theorem cost_pure_unique (c : K → Fin n → ℝ) (t : Fin n → ℝ) {k : K} {i : Fin n}
    (hk : ∀ j, c k j = if j = i then 1 else 0) :
    cost c t k = t i := by
  unfold cost
  rw [Finset.sum_eq_single i (fun j _ hj => by simp [hk j, hj])
    (fun h => absurd (Finset.mem_univ i) h)]
  simp [hk i]

/-- Uniqueness: if every pure vertex is present and all costs are strictly
positive, equal responses force equal parameters. -/
theorem eq_of_response_eq (c : K → Fin n → ℝ) (t s : Fin n → ℝ)
    (hpure : ∀ i, ∃ k, ∀ j, c k j = if j = i then 1 else 0)
    (ht : ∀ k, 0 < cost c t k) (hs : ∀ k, 0 < cost c s k)
    (hr : ∀ i, response c t i = response c s i) :
    t = s := by
  funext i
  obtain ⟨k, hk⟩ := hpure i
  calc t i = cost c t k := (cost_pure_unique c t hk).symm
    _ = cost c s k := cost_eq_of_response_eq c t s ht hs hr k
    _ = s i := cost_pure_unique c s hk

end FixedRank.Saddle

end

