import Matched.Ratio

/-! Ordering the unit transverse vector first guarantees admissible
pairings and gives a quadratic lower bound on the total separation. -/
namespace FixedRank.Matched
open Finset ProfileGain
variable {ι : Type*} [Fintype ι] {a D : ℕ} {q δ : ℝ}

theorem matched_gain (hq : 0 < q) (hu : q ≤ 1) (ha : 0 < a) (m t : ι → ℕ) (u : ι)
    (hk : (∑ i, m i) ≤ a) (ht : ∀ i, t i ≤ a) (ht' : ∀ i, t i ≤ m u + 1)
    (hone : t u = 1) (hm : δ*(a:ℝ)^2 ≤ (m u:ℝ)*((m u:ℝ)-1)) :
    Real.exp (δ * q^(4*a) * (min D a:ℕ) / 6) * profile q a (a+D) m t ≤
      profile q (a+D) a m t := by
  let k := ∑ i, m i
  have hmk (i : ι) : m i ≤ k := single_le_sum (fun j _ => Nat.zero_le (m j)) (mem_univ i)
  obtain ⟨e,hfirst⟩ := slots_first m u
  have heq (i : Fin k) (hi : i.val < m u) : e i = ⟨u, ⟨i.val,hi⟩⟩ := by
    obtain ⟨j,hj,hj'⟩ := hfirst ⟨i.val,hi⟩
    exact (congrArg e (Fin.ext hj.symm : i = j)).trans hj'
  have he (i : Fin k) : t (e i).1 ≤ i.val + (e i).2.val + 1 := by
    by_cases hi : i.val < m u
    · rw [heq i hi]
      simp [hone]
    · have := ht' (e i).1
      omega
  have hsum : δ*(a:ℝ)^2 ≤ ∑ i : Fin k, (sep m t e i:ℝ) := by
    let E (i : ℕ) := if h : i < k then sep m t e ⟨i,h⟩ else 0
    have hu' (i : ℕ) (hi : i < m u) : E i = 2*i := by
      have hik := hi.trans_le (hmk u)
      have hfst : (e ⟨i,hik⟩).1 = u := congrArg Sigma.fst (heq ⟨i,hik⟩ hi)
      have hsnd : (e ⟨i,hik⟩).2.val = i :=
        congrArg (fun z : Slots m => z.2.val) (heq ⟨i,hik⟩ hi)
      simp only [E, dite_eq_left hik, sep, hsnd, hfst, hone]
      omega
    have hs := unit_separation E (hmk u) hu'
    rw [← Fin.sum_univ_eq_sum_range (fun i => (E i:ℝ)) k] at hs
    refine (hm.trans hs).trans_eq (sum_congr rfl fun i _ => ?_)
    simp [E, i.isLt]
  apply (le_div_iff₀ (profile_pos hq _ _ _ _)).mp
  rw [profile_ratio hq m t rfl hk ht e he]
  refine profile_gain univ (fun i : Fin k => a-i.val) (sep m t e) hq hu ha ?_ hsum
  intro i _
  have hi : i.val < k := i.isLt
  have hj := (e i).2.isLt.trans_le (hmk (e i).1)
  have hka : k ≤ a := hk
  unfold sep
  omega

end FixedRank.Matched
