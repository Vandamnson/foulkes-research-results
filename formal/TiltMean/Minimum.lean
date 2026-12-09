import Saddle.Differential

namespace FixedRank.TiltMean
open Finset Saddle
noncomputable section
variable {K : Type*} [Fintype K] {n : ℕ}

def potential (c : K → Fin n → ℝ) (w t : Fin n → ℝ) : ℝ :=
  ∑ k, Real.exp ((∑ i, w i * t i) - cost c t k)

theorem potential_shift (c : K → Fin n → ℝ) (w : Fin n → ℝ) (g : ℝ)
    (hs : ∀ k, ∑ i, c k i = g) (htot : ∑ i, w i = g) (s : Fin n → ℝ) (m : ℝ) :
    potential c w (fun i => s i - m) = potential c w s := by
  have h1 : ∑ i, w i * (s i - m) = (∑ i, w i * s i) - g * m := by
    rw [← htot, Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  have h2 (k : K) : cost c (fun i => s i - m) k = cost c s k - g * m := by
    simp only [cost]
    rw [← hs k, Finset.sum_mul, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  simp only [potential]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [h1, h2 k]
  congr 1
  ring

omit [Fintype K] in
theorem cost_vertex (c : K → Fin n → ℝ) (g : ℝ) (t : Fin n → ℝ) (i : Fin n) (k : K)
    (hk : ∀ j, c k j = if j = i then g else 0) : cost c t k = g * t i := by
  simp [cost, hk, ite_mul]

theorem minimum [Nonempty (Fin n)] (c : K → Fin n → ℝ) (w : Fin n → ℝ) (g : ℝ)
    (hs : ∀ k, ∑ i, c k i = g) (hw : ∀ i, 0 < w i) (htot : ∑ i, w i = g)
    (hp : ∀ i, ∃ k, ∀ j, c k j = if j = i then g else 0) :
    ∃ t, IsLocalMin (potential c w) t := by
  have hcont : Continuous (potential c w) := by
    have he : potential c w =
        fun t => ∑ k, Real.exp ((∑ i, w i * t i) - ∑ i, c k i * t i) := rfl
    rw [he]
    fun_prop
  have hE : 0 ≤ potential c w 0 := by
    unfold potential
    exact Finset.sum_nonneg fun k _ => (Real.exp_pos _).le
  have hB : IsCompact (Set.Icc (0 : Fin n → ℝ) (fun i => potential c w 0 / w i)) :=
    isCompact_Icc
  have h0B : (0 : Fin n → ℝ) ∈ Set.Icc (0 : Fin n → ℝ) (fun i => potential c w 0 / w i) :=
    Set.mem_Icc.mpr ⟨le_rfl, fun i => div_nonneg hE (hw i).le⟩
  obtain ⟨t, -, hmin⟩ := hB.exists_isMinOn ⟨0, h0B⟩ hcont.continuousOn
  have hglob : ∀ s, potential c w t ≤ potential c w s := by
    intro s
    by_cases hle : potential c w s ≤ potential c w 0
    · obtain ⟨j, -, hj⟩ := Finset.exists_min_image Finset.univ s Finset.univ_nonempty
      have hu := potential_shift c w g hs htot s (s j)
      have hu0 : ∀ i, 0 ≤ s i - s j := fun i => sub_nonneg.mpr (hj i (Finset.mem_univ i))
      obtain ⟨k, hk⟩ := hp j
      have hck : cost c (fun i => s i - s j) k = 0 := by
        rw [cost_vertex c g _ j k hk]
        simp
      have hterm : Real.exp ((∑ i, w i * (s i - s j)) - cost c (fun i => s i - s j) k) ≤
          potential c w (fun i => s i - s j) := by
        unfold potential
        exact Finset.single_le_sum
          (f := fun k => Real.exp ((∑ i, w i * (s i - s j)) - cost c (fun i => s i - s j) k))
          (fun k _ => (Real.exp_pos _).le) (Finset.mem_univ k)
      rw [hck, sub_zero] at hterm
      have hexp := Real.add_one_le_exp (∑ i, w i * (s i - s j))
      have hmem : (fun i => s i - s j) ∈
          Set.Icc (0 : Fin n → ℝ) (fun i => potential c w 0 / w i) := by
        refine Set.mem_Icc.mpr ⟨fun i => hu0 i, fun i => ?_⟩
        show s i - s j ≤ potential c w 0 / w i
        have hsingle : w i * (s i - s j) ≤ ∑ l, w l * (s l - s j) :=
          Finset.single_le_sum (f := fun l => w l * (s l - s j))
            (fun l _ => mul_nonneg (hw l).le (hu0 l)) (Finset.mem_univ i)
        rw [le_div_iff₀ (hw i), mul_comm]
        linarith
      exact (isMinOn_iff.mp hmin _ hmem).trans hu.le
    · exact (isMinOn_iff.mp hmin 0 h0B).trans (not_le.mp hle).le
  exact ⟨t, (isMinOn_univ_iff.mpr hglob).isLocalMin Filter.univ_mem⟩

end
end FixedRank.TiltMean

