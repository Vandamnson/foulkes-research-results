import WiderStrip.WideFill
import FirstStrip.Seed

namespace FixedRank.WiderStrip
open FreeLayer

theorem large :
    ∃ S : ℕ, ∀ n s t : ℕ, S ≤ s → s ≤ n+t → n ≤ 3*s → 1000000*t^2 ≤ n →
    ∃ D : ℕ, 302 ≤ D ∧ D ≤ n ∧ s ≤ 100*D^2 ∧ 16*t ≤ D ∧
      (Real.exp 104)^2 ≤ D ∧ (D:ℝ)^D < block n (n+t) (n+t) s := by
  obtain ⟨N,hN⟩ := FirstStrip.seed
  obtain ⟨R,hR⟩ := exists_nat_gt ((Real.exp 104)^2)
  refine ⟨10000+100*(N+R+302)^2,?_⟩
  intro n s t hs hsn hns ht
  obtain ⟨D,m,u,g,i,j,k,hD,hsD,hm,hm',htD,hlo,hhi,hn,hr,hy,hu,hDn⟩ :=
    fill hsn hns (by omega) ht
  have hd : N+R+302 ≤ D := by
    by_contra! he
    have := Nat.pow_lt_pow_left he (by decide : 2 ≠ 0)
    omega
  have h := hN D m u g (by omega) hm hm' hlo hhi hu
  have hh := (block_raise m (u+g) u hDn).trans (FirstStrip.augment i j k (by omega))
  rw [hn,hr,hy] at hh
  have h' := hh.trans (block_raise _ _ _ (Nat.le_add_right n t))
  exact ⟨D,by omega,hDn,hsD,htD,hR.le.trans (by exact_mod_cast (show R ≤ D by omega)),
    h.trans_le (by exact_mod_cast h')⟩

end FixedRank.WiderStrip
