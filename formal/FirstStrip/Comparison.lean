import FirstStrip.Seed
import FirstStrip.Partition
import FirstStrip.Axis
import CapSlice.Compare
import Layers.Schur

/-! The first unrestricted second row above a. The threshold in the
third part for strictness is independent of both degrees. -/
namespace FixedRank.FirstStrip
open FreeLayer Finset

theorem beat :
    ∃ S : ℕ, ∀ n s : ℕ, S ≤ s → s ≤ n → ∀ a : ℕ,
      binaryCount a n s < block n n n s := by
  obtain ⟨S,hS⟩ := large
  refine ⟨S,?_⟩
  intro n s hs hn a
  obtain ⟨D,hD,hDn,hsize,hR,h⟩ := hS n s hs hn
  exact_mod_cast (partition_small (a:=a) hD hDn hsize hR).trans_lt h

theorem tail_mass (l : Shape 2) : mass (tail l) = l 1 + l 2 := by
  rw [mass,Fin.sum_univ_two]
  rfl

theorem strict :
    ∃ S : ℕ, ∀ a b : ℕ, 3 ≤ a → a < b → ∀ l : Shape 2, Antitone l →
      l 1 = a+1 → S ≤ l 2 → coeff a b l < coeff b a l := by
  obtain ⟨S,hS⟩ := beat
  refine ⟨S,?_⟩
  rintro (_|a) b ha hab l hl hr hs
  · omega
  have h2 : l 2 ≤ a+2 := (hl (by decide : (1:Fin 3) ≤ 2)).trans_eq hr
  have ht : Antitone (tail l) := fun _ _ hij => hl (Fin.succ_le_succ_iff.mpr hij)
  have hm : mass (tail l) + tail l 0 ≤ (a+1)*(a+2) := by
    rw [tail_mass,show tail l 0 = l 1 from rfl,hr]
    have h := Nat.mul_le_mul_right (a+2) ha
    omega
  have hg := CapSlice.one_layer ht hm hab (show tail l 0 ≤ a+2 from hr.le) (Nat.le_succ _)
  rw [Nat.Ioc_succ_singleton,sum_singleton,← block_tail ht hm,hr] at hg
  have h := (axis (a:=a+1) hr).trans_lt (hS (a+2) (l 2) hs h2 (a+1))
  exact sub_pos.mp ((sub_pos.mpr (Int.ofNat_lt.mpr h)).trans_le hg)

theorem first_strip :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
      ∀ l : Shape 2, Antitone l → l 1 = a+1 → Compare a b l := by
  obtain ⟨S,hS⟩ := strict
  refine ⟨2*S+3,?_⟩
  intro a b ha hab l hl hr
  rcases hab.eq_or_lt with rfl|hlt
  · exact le_rfl
  by_cases hs : S ≤ l 2
  · exact (hS a b (by omega) hlt l hl hr hs).le
  exact tail_third_compare (d:=0) (by omega) hab hl (by rw [tail_mass]; omega)

theorem schur_first :
    ∃ N : ℕ, ∀ a b : ℕ, N ≤ a → a ≤ b →
    ∀ (S T : Finset (Shape 2)) (m n : Shape 2 → ℤ),
      SchurExpansion a b S m → SchurExpansion b a T n →
    ∀ l : Shape 2, IsShape a b l → l 1 ≤ a+1 → m l ≤ n l := by
  obtain ⟨N,hN⟩ := first_strip
  refine ⟨N+3,?_⟩
  intro a b ha hab S T m n hm hn l hl hr
  have hl' : IsShape b a l := ⟨hl.1,hl.2.trans (Nat.mul_comm a b)⟩
  rw [← schur_extraction hm hl,← schur_extraction hn hl']
  rcases hr.eq_or_lt with he|hlt
  · exact hN a b (by omega) hab l hl.1 he
  · exact narrow_rank (d:=1) (fun _ _ h => hl.1 (Fin.succ_le_succ_iff.mpr h))
      (show l 1 ≤ a by omega) (by omega) hab

end FixedRank.FirstStrip
