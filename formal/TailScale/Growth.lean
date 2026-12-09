import TailScale.Balance

/-! In a box with two large entries, the balancing scale grows faster
than the square root of n and slower than n, uniformly in the entries. -/
namespace FixedRank.TailScale
open Finset
variable {d n H K Q : ℕ} {v : Slot d}

theorem small_scale (hn : Q * (2*Q+1)^d ≤ n) (hv : ∀ i, v i ≤ 2*n)
    (hH : 0 < H) (hs : H ≤ size v H) : Q*H ≤ n := by
  by_contra h
  have hlt : n < Q*H := Nat.lt_of_not_ge h
  have hside (i : Fin d) : v i / H + 1 ≤ 2*Q+1 := by
    have hi : v i / H < 2*Q := by
      rw [Nat.div_lt_iff_lt_mul hH,Nat.mul_assoc]
      have := hv i
      omega
    omega
  have hu : H ≤ (2*Q+1)^d := by
    refine hs.trans ?_
    calc
      size v H ≤ ∏ _i : Fin d, (2*Q+1) :=
        prod_le_prod₀ (fun _ _ => Nat.zero_le _) (fun i _ => hside i)
      _ = _ := by rw [prod_const,card_univ,Fintype.card_fin]
  exact h ((Nat.mul_le_mul_left Q hu).trans hn)

theorem two_factor_bound {i j : Fin d} (hij : i ≠ j) (hi : n ≤ v i)
    (hj : n ≤ K*v j) (hH : 0 < H) (hs : size v (H+1) < H+1) :
    n^2 ≤ 4*K*H^3 := by
  let f := fun z : Fin d => v z / (H+1) + 1
  have hp : f i * f j ≤ H := by
    calc
      _ = ∏ z ∈ ({i,j} : Finset (Fin d)), f z := (prod_pair hij).symm
      _ ≤ ∏ z, f z := prod_le_prod_of_subset_of_one_le (subset_univ _)
        (fun z _ _ => Nat.succ_pos (v z / (H+1)))
      _ ≤ H := Nat.le_of_lt_succ hs
  have hside (z : Fin d) : v z ≤ 2*H*f z := by
    calc
      _ ≤ (H+1)*f z := (Nat.lt_mul_div_succ _ (Nat.succ_pos H)).le
      _ ≤ _ := Nat.mul_le_mul_right _ (by omega)
  calc
    n^2 = n*n := by rw [pow_two]
    _ ≤ (2*H*f i) * (K*(2*H*f j)) :=
      Nat.mul_le_mul (hi.trans (hside i)) (hj.trans (Nat.mul_le_mul_left _ (hside j)))
    _ = 4*K*H^2 * (f i*f j) := by ring
    _ ≤ 4*K*H^2 * H := Nat.mul_le_mul_left _ hp
    _ = _ := by ring

theorem growth (d K P : ℕ) :
    ∃ N : ℕ, ∀ (n H : ℕ) (v : Slot d) (i j : Fin d), N ≤ n →
      (∀ z, v z ≤ 2*n) → i ≠ j → n ≤ v i → n ≤ K*v j →
      0 < H → H ≤ size v H → size v (H+1) < H+1 →
      P ≤ H ∧ P*H ≤ n ∧ P*n ≤ H^2 := by
  let Q := P*(4*K)+P+1
  refine ⟨Q*(2*Q+1)^d+1,?_⟩
  intro n H v i j hn hv hij hi hj hH hlo hhi
  have hQ : Q*H ≤ n := small_scale (by omega) hv hH hlo
  have h₁ : P*H ≤ n := (Nat.mul_le_mul_right H (show P ≤ Q by unfold Q; omega)).trans hQ
  have h₂ : P*n ≤ H^2 := by
    apply Nat.le_of_mul_le_mul_right _ (show 0 < n by omega)
    calc
      P*n*n = P*n^2 := by ring
      _ ≤ P*(4*K*H^3) := Nat.mul_le_mul_left _ (two_factor_bound hij hi hj hH hhi)
      _ = H^2 * (P*(4*K)*H) := by ring
      _ ≤ H^2 * n := Nat.mul_le_mul_left _
        ((Nat.mul_le_mul_right H (show P*(4*K) ≤ Q by unfold Q; omega)).trans hQ)
  have h₃ : H ≤ n := (Nat.le_mul_of_pos_left H (show 0 < Q by unfold Q; omega)).trans hQ
  refine ⟨?_,h₁,h₂⟩
  apply Nat.le_of_mul_le_mul_right _ hH
  rw [← pow_two]
  exact (Nat.mul_le_mul_left P h₃).trans h₂

end FixedRank.TailScale
