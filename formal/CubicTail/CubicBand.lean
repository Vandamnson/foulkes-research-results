import CubicTail.CubicWins
import FirstStrip.Comparison

/-! A uniform band of width proportional to the
smaller degree, for every fixed rank with at most a constant times (a+1)^(2/3) boxes
below row three. There is no condition on the degree ratio. -/
namespace FixedRank.CubicTail
open RankLayer LowerCost Finset

theorem strict (d K : ℕ) :
    ∃ A N : ℕ, 600 ≤ A ∧ ∀ a b t : ℕ, N ≤ a → a < b → A*t ≤ a+1 →
    ∀ l : Shape (d+2), Antitone l → l 1 = a+1+t → a+1 ≤ 3*l 2 → (mass (extra l))^3 ≤ K*(a+1)^2 →
      coeff a b l < coeff b a l := by
  obtain ⟨A,S,hA,hS⟩ := wins d K
  obtain ⟨T,hT⟩ := fraction 1 K
  refine ⟨A,S+T+400,hA,?_⟩
  rintro (_|a) b t ha hab ht l hl hr hn hw
  · omega
  have hw' := hT (a+2) (mass (extra l)) (by omega) hw
  have ht' := (Nat.mul_le_mul_right t hA).trans ht
  have h2 : l 2 ≤ a+2+t := (hl (show (1:Fin (d+3)) ≤ 2 by
    rw [← one_index d,← two_index d]; exact Fin.succ_le_succ_iff.mpr (Fin.zero_le _))).trans_eq hr
  have htail : Antitone (tail l) := fun _ _ hij => hl (Fin.succ_le_succ_iff.mpr hij)
  have hm : mass (tail l) + tail l 0 ≤ (a+1)*(a+2) := by
    rw [tail_size,show tail l 0 = l 1 from congrArg l (one_index d),hr]
    have hh := Nat.mul_le_mul_right (a+2) (show 6 ≤ a+1 by omega)
    omega
  have hc : a+1 ≤ a+2+t := by omega
  have hg := CapSlice.one_layer htail hm hab (show tail l 0 ≤ a+2+t from (congrArg l (one_index d)).le.trans hr.le) hc
  have hm' := hm.trans (Nat.mul_le_mul_left (a+1) (show a+2 ≤ a+2+t by omega))
  rw [← block_tail htail hm'] at hg
  have h := hS (a+2) t l hl hr (by omega) h2 hn ht hw
  exact sub_pos.mp ((sub_pos.mpr h).trans_le hg)

theorem band (d K : ℕ) :
    ∃ A N : ℕ, 600 ≤ A ∧ ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape (d+2), Antitone l → A*(l 1-(a+1)) ≤ a+1 →
      (mass (extra l))^3 ≤ K*(a+1)^2 → Compare a b l := by
  obtain ⟨A,N,hA,hN⟩ := strict d K
  obtain ⟨T,hT⟩ := fraction 1 K
  refine ⟨A,N+T+d+400,hA,?_⟩
  intro a b ha hab l hl hr hx
  rcases hab.eq_or_lt with rfl|hlt
  · exact le_rfl
  by_cases hw : l 1 ≤ a
  · exact narrow_rank (d:=d+1) (fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h))
      (by simpa only [tail,one_index] using hw) (by omega) hab
  let t := l 1-(a+1)
  have he : l 1 = a+1+t := by unfold t; omega
  by_cases hn : a+1 ≤ 3*l 2
  · exact (hN a b t (by omega) hlt hr l hl he hn hx).le
  have hsmall := hT (a+1) (mass (extra l)) (by omega) hx
  apply tail_third_compare (d:=d) (by omega) hab hl
  rw [tail_size]
  have ht : 600*t ≤ a+1 := (Nat.mul_le_mul_right t hA).trans hr
  omega

theorem schur_band (d K : ℕ) :
    ∃ A N : ℕ, 600 ≤ A ∧ ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape (d+2))) (m n : Shape (d+2) → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape (d+2), IsShape a b l → A*(l 1-(a+1)) ≤ a+1 →
      (mass (extra l))^3 ≤ K*(a+1)^2 → m l ≤ n l := by
  obtain ⟨A,N,hA,hN⟩ := band d K
  refine ⟨A,N,hA,?_⟩
  intro a b ha hab S T m n hm hn l hl hr hx
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl,← schur_extraction hn hl']
  exact hN a b ha hab l hl.1 hr hx

end FixedRank.CubicTail
