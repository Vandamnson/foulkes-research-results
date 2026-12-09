import WideRank.RankTotal
import FirstStrip.Comparison

/-! A uniform band of width proportional to the
smaller degree, for every fixed rank with at most sqrt(a) boxes
below row three. There is no condition on the degree ratio. -/
namespace FixedRank.WideRank
open RankLayer LowerCost Finset

theorem strict (d : ℕ) :
    ∃ N : ℕ, ∀ a b t : ℕ, N ≤ a → a < b → 3000000000000000*t ≤ a+1 →
    ∀ l : Shape (d+2), Antitone l → l 1 = a+1+t → a+1 ≤ 3*l 2 → (mass (extra l))^2 ≤ a →
      coeff a b l < coeff b a l := by
  obtain ⟨S,hS⟩ := wins d
  refine ⟨S+400,?_⟩
  rintro (_|a) b t ha hab ht l hl hr hn hw
  · omega
  have hw' := LowerSeed.fraction (C:=1) (n:=a+2) (w:=mass (extra l)) (by omega) (by omega)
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
  have h := hS (a+2) t l hl hr (by omega) h2 hn ht (by omega)
  exact sub_pos.mp ((sub_pos.mpr h).trans_le hg)

theorem band (d : ℕ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape (d+2), Antitone l → 3000000000000000*(l 1-(a+1)) ≤ a+1 →
      (mass (extra l))^2 ≤ a → Compare a b l := by
  obtain ⟨N,hN⟩ := strict d
  refine ⟨N+d+400,?_⟩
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
  have hsmall := LowerSeed.fraction (C:=1) (n:=a+1) (w:=mass (extra l)) (by omega) (by omega)
  apply tail_third_compare (d:=d) (by omega) hab hl
  rw [tail_size]
  change 3000000000000000*t ≤ a+1 at hr
  omega

theorem schur_band (d : ℕ) :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape (d+2))) (m n : Shape (d+2) → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape (d+2), IsShape a b l → 3000000000000000*(l 1-(a+1)) ≤ a+1 →
      (mass (extra l))^2 ≤ a → m l ≤ n l := by
  obtain ⟨N,hN⟩ := band d
  refine ⟨N,?_⟩
  intro a b ha hab S T m n hm hn l hl hr hx
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl,← schur_extraction hn hl']
  exact hN a b ha hab l hl.1 hr hx

end FixedRank.WideRank
