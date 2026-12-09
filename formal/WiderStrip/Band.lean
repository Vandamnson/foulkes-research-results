import WiderStrip.Total
import FirstStrip.Comparison

/-! A uniform band of width proportional to the square root of the
smaller degree, with no condition on the third row or the degree ratio. -/
namespace FixedRank.WiderStrip
open FreeLayer Finset

theorem strict :
    ∃ N : ℕ, ∀ a b t : ℕ, N ≤ a → a < b → 1000000*t^2 ≤ a+1 →
    ∀ l : Shape 2, Antitone l → l 1 = a+1+t → a+1 ≤ 3*l 2 →
      coeff a b l < coeff b a l := by
  obtain ⟨S,hS⟩ := wins
  refine ⟨3*S+6,?_⟩
  rintro (_|a) b t ha hab ht l hl hr hn
  · omega
  have h2 : l 2 ≤ a+2+t := (hl (by decide : (1:Fin 3) ≤ 2)).trans_eq hr
  have htail : Antitone (tail l) := fun _ _ hij => hl (Fin.succ_le_succ_iff.mpr hij)
  have hm : mass (tail l) + tail l 0 ≤ (a+1)*(a+2) := by
    rw [FirstStrip.tail_mass,show tail l 0 = l 1 from rfl,hr]
    have hh := Nat.mul_le_mul_right (a+2) (show 6 ≤ a+1 by omega)
    have hsq : t ≤ t^2 := by nlinarith
    omega
  have hc : a+1 ≤ a+2+t := by omega
  have hg := CapSlice.one_layer htail hm hab (show tail l 0 ≤ a+2+t from hr.le) hc
  have hm' := hm.trans (Nat.mul_le_mul_left (a+1) (show a+2 ≤ a+2+t by omega))
  rw [← block_tail htail hm',hr] at hg
  have h := hS (a+2) t l hr (by omega) h2 hn ht
  exact sub_pos.mp ((sub_pos.mpr h).trans_le hg)

theorem band :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ l : Shape 2, Antitone l → 1000000*(l 1-(a+1))^2 ≤ a+1 → Compare a b l := by
  obtain ⟨N,hN⟩ := strict
  refine ⟨N+3,?_⟩
  intro a b ha hab l hl hr
  rcases hab.eq_or_lt with rfl|hlt
  · exact le_rfl
  by_cases hw : l 1 ≤ a
  · exact narrow_rank (d:=1) (fun _ _ h => hl (Fin.succ_le_succ_iff.mpr h)) hw (by omega) hab
  let t := l 1-(a+1)
  have he : l 1 = a+1+t := by unfold t; omega
  by_cases hn : a+1 ≤ 3*l 2
  · exact (hN a b t (by omega) hlt hr l hl he hn).le
  apply tail_third_compare (d:=0) (by omega) hab hl
  rw [FirstStrip.tail_mass]
  have ht : t ≤ t^2 := by nlinarith
  change 1000000*t^2 ≤ a+1 at hr
  omega

theorem schur_band :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l → 1000000*(l 1-(a+1))^2 ≤ a+1 → m l ≤ n l := by
  obtain ⟨N,hN⟩ := band
  refine ⟨N,?_⟩
  intro a b ha hab S T m n hm hn l hl hr
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl,← schur_extraction hn hl']
  exact hN a b ha hab l hl.1 hr

end FixedRank.WiderStrip
