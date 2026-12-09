import FirstStrip.Fill
import FirstStrip.Small
import Abundance.Target

/-! Place a nearly rectangular block with the full dimension of its
highest space inside the increment at r = a+1. -/
namespace FixedRank.FirstStrip
open FreeLayer

theorem seed :
    ∃ N : ℕ, ∀ D m u g : ℕ, N ≤ D → 6*D ≤ m → m ≤ 8*D →
      3*u+2*g ≤ m*D → m*D < 3*u+2*g+D → m*D ≤ 6*u →
      (D:ℝ)^D < block m D (u+g) u := by
  obtain ⟨N,hN⟩ := Abundance.many 1 8 1 (by decide) (by norm_num : (0:ℝ) < 1/6)
  refine ⟨N+1,?_⟩
  intro D m u g hD hm hm' hlo hhi hu
  let l : Shape 2 := ![m*D-(u+g)-u,u+g,u]
  have h0 : l 0 = m*D-(u+g)-u := rfl
  have h1 : l 1 = u+g := rfl
  have h2 : l 2 = u := rfl
  have hs : IsShape m D l := by
    constructor
    · intro i j hij
      fin_cases i <;> fin_cases j <;> simp [l] at * <;> omega
    · rw [Fin.sum_univ_three,h0,h1,h2]
      omega
  have hδ : ∀ i, 1/6 * (D:ℝ) * m ≤ (l i : ℝ) := by
    intro i
    have hl : u ≤ l i := hs.1 (show i ≤ 2 by exact Fin.le_last _)
    have h : (m:ℝ)*D ≤ 6*u := by exact_mod_cast hu
    linarith only [h,show (u:ℝ) ≤ l i by exact_mod_cast hl]
  have h := hN D m (by omega) hm hm' l ⟨hs.1,hs.2.trans (Nat.mul_comm _ _)⟩ hδ
  rw [one_mul] at h
  obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  have he := block_full hs (by rw [h0,h1]; omega)
  rw [← he,Int.cast_natCast] at h
  exact h

theorem large :
    ∃ S : ℕ, ∀ n s : ℕ, S ≤ s → s ≤ n → ∃ D : ℕ, 0 < D ∧ D ≤ n ∧
      s ≤ 100*D^2 ∧ Real.exp 104 ≤ D ∧ (D:ℝ)^D < block n n n s := by
  obtain ⟨N,hN⟩ := seed
  obtain ⟨R,hR⟩ := exists_nat_gt (Real.exp 104)
  refine ⟨10000+100*(N+R)^2,?_⟩
  intro n s hs hsn
  obtain ⟨D,m,u,g,i,j,k,hD,hsD,hm,hm',_,hlo,hhi,hn,hr,ht,hu,hDn⟩ := fill hsn (by omega)
  have hd : N+R ≤ D := by
    by_contra! he
    have := Nat.pow_lt_pow_left he (by decide : 2 ≠ 0)
    omega
  have h := hN D m u g (by omega) hm hm' hlo hhi hu
  have hh := (block_raise m (u+g) u hDn).trans (augment i j k (by omega))
  rw [hn,hr,ht] at hh
  exact ⟨D,by omega,hDn,hsD,hR.le.trans (by exact_mod_cast (show R ≤ D by omega)),
    h.trans_le (by exact_mod_cast hh)⟩

end FixedRank.FirstStrip
