import Abundance.Target
import FixedRank.DropLast

/-! A uniform multiplicity threshold for all initial supports of length
at least three, with a lower bound on the positive parts only. -/
namespace FixedRank.Universal
open Finset

theorem many (d J P L : ℕ) (hJ : 2*P+4 ≤ J) (hL : 0 < L) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ (l : Shape d) (m : Fin (d+1)),
      2 ≤ m.val → IsShape (J*a) a l →
      (∀ i, i ≤ m → a^2 ≤ L*l i) → (∀ i, m < i → l i = 0) →
      (a:ℝ)^(P*a) < (coeff (J*a) a l : ℝ) := by
  induction d with
  | zero =>
    refine ⟨0, ?_⟩
    intro a _ l m hm
    omega
  | succ d ih =>
    obtain ⟨N,hN⟩ := ih
    by_cases hd : 1 ≤ d
    · have hpos : 0 < ((L*J : ℕ) : ℝ) :=
        Nat.cast_pos.mpr (Nat.mul_pos hL (by omega))
      obtain ⟨M,hM⟩ := Abundance.many d J P hd (one_div_pos.mpr hpos)
      refine ⟨N+M, ?_⟩
      intro a ha l m hm hl hlo hz
      cases m using Fin.lastCases with
      | last =>
        have hs : IsShape a (J*a) l := ⟨hl.1,hl.2.trans (Nat.mul_comm _ _)⟩
        refine hM a (J*a) (by omega) (Nat.mul_le_mul_right a hJ) le_rfl l hs ?_
        intro i
        rw [one_div, mul_assoc, inv_mul_le_iff₀ hpos]
        have hbound : a * (J*a) ≤ L*J*l i := by
          calc
            a * (J*a) = J*a^2 := by ring
            _ ≤ J*(L*l i) := Nat.mul_le_mul_left J (hlo i (Fin.le_last i))
            _ = L*J*l i := by ring
        exact_mod_cast hbound
      | cast m =>
        have hz' := hz _ (Fin.castSucc_lt_last m)
        have hs : IsShape (J*a) a (d := d) (fun i => l i.castSucc) := by
          refine ⟨fun i j hij => hl.1 (Fin.castSucc_le_castSucc_iff.mpr hij), ?_⟩
          have he := hl.2
          rw [Fin.sum_univ_castSucc, hz', Nat.add_zero] at he
          exact he
        rw [drop_last_coeff hl hz']
        exact hN a (by omega) (fun i => l i.castSucc) m hm hs
          (fun i hi => hlo i.castSucc (Fin.castSucc_le_castSucc_iff.mpr hi))
          (fun i hi => hz i.castSucc (Fin.castSucc_lt_castSucc_iff.mpr hi))
    · refine ⟨0, ?_⟩
      intro a _ l m hm
      omega

/-- Find the last positive part instead of specifying its index. -/
theorem many_positive (d J P L : ℕ) (hJ : 2*P+4 ≤ J) (hL : 0 < L) :
    ∃ N : ℕ, ∀ a : ℕ, N ≤ a → ∀ l : Shape d, IsShape (J*a) a l →
      (∃ i : Fin (d+1), 2 ≤ i.val ∧ 0 < l i) →
      (∀ i, 0 < l i → a^2 ≤ L*l i) →
      (a:ℝ)^(P*a) < (coeff (J*a) a l : ℝ) := by
  obtain ⟨N,hN⟩ := many d J P L hJ hL
  refine ⟨N, ?_⟩
  intro a ha l hl hthree hlo
  obtain ⟨i,hi,hp⟩ := hthree
  let S := univ.filter (fun j => 0 < l j)
  have hiS : i ∈ S := mem_filter.mpr ⟨mem_univ _,hp⟩
  have hne : S.Nonempty := ⟨i,hiS⟩
  let m := S.max' hne
  have hmp : 0 < l m := (mem_filter.mp (S.max'_mem hne)).2
  have him : i ≤ m := S.le_max' i hiS
  have hm : 2 ≤ m.val := hi.trans (Fin.le_def.mp him)
  refine hN a ha l m hm hl (fun j hj => hlo j (hmp.trans_le (hl.1 hj))) ?_
  intro j hj
  by_contra hn
  have hjS : j ∈ S := mem_filter.mpr ⟨mem_univ _,Nat.pos_of_ne_zero hn⟩
  exact hj.not_ge (S.le_max' j hjS)

end FixedRank.Universal
