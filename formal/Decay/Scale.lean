import Decay.Box

/-! A fixed fraction of the degree gives a box with room for a further
translation by its full width. Its cardinality is comparable to that of
the entire simplex, with a constant depending only on the rank. -/
namespace FixedRank.Decay
open Concentration (Letters)

def width (d g : ℕ) : ℕ := g / (d+2)

def factor (d : ℕ) : ℕ := 2*(d+2)

theorem width_budget (d g : ℕ) : (d+1)*width d g + width d g ≤ g := by
  rw [← Nat.succ_mul]
  exact Nat.mul_div_le g (d+2)

theorem width_pos {d g : ℕ} (hg : d+2 ≤ g) : 1 ≤ width d g :=
  Nat.div_pos hg (by omega)

theorem width_cover {d g : ℕ} (hg : d+2 ≤ g) : g+1 ≤ factor d * width d g := by
  have he : g % (d+2) + (d+2)*width d g = g := Nat.mod_add_div g (d+2)
  have hr := Nat.mod_lt g (by omega : 0 < d+2)
  have hw := Nat.mul_le_mul_left (d+2) (width_pos hg)
  rw [mul_one] at hw
  rw [factor, mul_assoc]
  omega

theorem letters_upper {d g : ℕ} (hg : d+2 ≤ g) :
    Fintype.card (Letters d g) ≤ factor d ^ (d+1) * width d g ^ (d+1) := by
  rw [← mul_pow]
  exact (letters_card_le d g).trans (Nat.pow_le_pow_left (width_cover hg) _)

theorem letters_lower (d g : ℕ) : width d g ^ (d+1) ≤ Fintype.card (Letters d g) := by
  let e := box (0 : Fin (d+1)) (width d g) (width_budget d g)
  rw [← box_card d (width d g)]
  exact Fintype.card_le_of_injective e e.injective

theorem letters_quadratic {d g : ℕ} (hd : 1 ≤ d) (hg : d+2 ≤ g) :
    width d g ^ 2 ≤ Fintype.card (Letters d g) :=
  (Nat.pow_le_pow_right (width_pos hg) (show 2 ≤ d+1 by omega)).trans (letters_lower d g)

end FixedRank.Decay
