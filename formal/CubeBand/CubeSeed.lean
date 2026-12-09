import TripleChart.Exponential
import CubeBand.CubeFill
import FirstStrip.Seed

/-! Fill all three row requirements while retaining the dimension
of the projected family. Only the correction block uses asymptotics. -/
namespace FixedRank.CubeBand
open FreeLayer

theorem lower : ∃ N : ℕ, ∀ L n t s : ℕ, N ≤ L → 1000*L^3 ≤ s → s ≤ n+t →
    100*t ≤ s → 2^(L^2) ≤ block n (n+t) (n+t) s := by
  obtain ⟨D,hD⟩ := FirstStrip.seed
  refine ⟨D+10,?_⟩
  intro L n t s hL hs hsn ht
  obtain ⟨m,u,g,i,j,k,hm,hm',hlo,hhi,hu,hd,hb,ha,hr,hs'⟩ :=
    fill (D:=D+10) (by omega) hL (by omega) hs hsn ht
  have hp : 0 < block m (D+10) (u+g) u := by
    have h := hD (D+10) m u g (by omega) hm hm' hlo hhi hu
    exact (Nat.cast_pos (α:=ℝ)).mp ((by positivity : (0:ℝ) < ((D+10:ℕ):ℝ)^(D+10)).trans h)
  have hz := hp.trans_le (block_raise _ _ _ hd)
  have hx := TripleChart.exponential (show 10 ≤ L by omega)
  have hy := (hx.trans (block_raise _ _ _ hb)).trans (block_add hz)
  let M := TripleChart.mass L
  change 2^(L^2) ≤ block (3+2*L^2+m) (n+t) (4*M+(u+g)) (4*M+u) at hy
  rw [← Nat.add_assoc (4*M) u g] at hy
  have hw := hy.trans (FirstStrip.augment (m:=3+2*L^2+m) (u:=4*M+u)
    (g:=g) i j k (show 4 ≤ n+t by omega))
  change 4*M+(u+g)+i*2+j*4+k*2 = n+t at hr
  change 4*M+u+i*2+j*4 = s at hs'
  rw [← Nat.add_assoc (4*M) u g] at hr
  rw [ha,hr,hs'] at hw
  exact hw

end FixedRank.CubeBand
