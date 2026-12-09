import Margin.Ternary
import Saddle.MonomialCalibration
import Saddle.Triangle

/-! Ordinary ordered saddle radii in the two free coordinates of a
triangular monomial alphabet. Either coordinate may index the lines. -/
namespace FixedRank.CompactEdge
open Finset Margin Saddle
noncomputable section

def tri (a : ℕ) (f : ℕ → ℕ → ℝ) : ℝ :=
  ∑ j ∈ range (a+1), ∑ i ∈ range (a+1-j), f i j

def weight (z q t : ℝ) (i j : ℕ) : ℝ := occ (q^i * (z*t^j))

theorem tri_swap (a : ℕ) (f : ℕ → ℕ → ℝ) :
    tri a f = tri a (fun i j => f j i) := by
  have line (j : ℕ) (g : ℕ → ℝ) :
      ∑ i ∈ range (a+1-j), g i = ∑ i ∈ range (a+1), if i+j ≤ a then g i else 0 := by
    rw [← sum_filter]
    refine sum_congr ?_ fun _ _ => rfl
    ext i
    simp only [mem_filter,mem_range]
    omega
  unfold tri
  simp_rw [line]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  rw [Nat.add_comm j i]

theorem tri_sum (a : ℕ) (f : ℕ → ℕ → ℝ) :
    (∑ k : Cell 3 a, f (power k 1) (power k 2)) = tri a f := by
  calc
    _ = ∑ p : (Σ j : Fin (a+1), Fin (a+1-j.val)), f p.2.val p.1.val :=
      Equiv.sum_comp (triangleEquiv a) (fun p => f p.2.val p.1.val)
    _ = _ := by
      rw [Fintype.sum_sigma, tri, ← Fin.sum_univ_eq_sum_range]
      exact sum_congr rfl fun j _ => Fin.sum_univ_eq_sum_range (fun i => f i j.val) _

theorem ordered {a : ℕ} (ha : 0 < a) (b : ℕ) (l : Fin 3 → ℝ)
    (hl : Antitone l) (hp : ∀ i, 0 < l i) (hs : (∑ i, l i) = (b:ℝ)*a) :
    ∃ z q t : ℝ, 0 < z ∧ z < 1 ∧ 0 < t ∧ t ≤ q ∧ q ≤ 1 ∧
      tri a (weight z q t) = b ∧
      tri a (fun i j => (i:ℝ)*weight z q t i j) = l 1 ∧
      tri a (fun i j => (j:ℝ)*weight z q t i j) = l 2 := by
  obtain ⟨z,x,hz,hz1,hx0,hx,hxp,_,hm,hr⟩ :=
    exists_positive_radii (n:=2) ha b l hl hp hs
  have hw (k : Cell 3 a) :
      monomialMean z x k = weight z (x 1) (x 2) (power k 1) (power k 2) := by
    unfold monomialMean monomialParam weight occ
    rw [Fin.prod_univ_three,hx0,one_pow,one_mul,mul_left_comm z]
  refine ⟨z,x 1,x 2,hz,hz1,(hxp 2).1,hx (by decide),(hxp 1).2,?_,?_,?_⟩
  · rw [← tri_sum]
    simpa only [hw] using hm
  · rw [← tri_sum]
    simpa only [hw] using hr 1
  · rw [← tri_sum]
    simpa only [hw] using hr 2

end
end FixedRank.CompactEdge
