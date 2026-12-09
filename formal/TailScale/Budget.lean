import TailScale.Select

/-! Given any prescribed fraction of the balanced scale, select a
linear width that keeps the full exponent below that fraction. -/
namespace FixedRank.TailScale
open Finset ManyEuler
variable {d : ℕ}

theorem rate {D w : Slot d} {q H : ℕ} (hd : ∀ i, 0 < D i)
    (hp : ∀ i, q*w i ≤ H*D i) : (q:ℝ)*charge D w ≤ (d:ℝ)*H := by
  unfold charge
  rw [mul_sum]
  have hs : (d:ℝ)*H = ∑ _i : Fin d, (H:ℝ) := by simp
  rw [hs]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_div_assoc,div_le_iff₀ (Nat.cast_pos.mpr (hd i))]
  exact_mod_cast hp i

theorem volume_cast (D : Slot d) :
    volume D = ((∏ i, (D i + 1) : ℕ):ℝ) := by simp [volume]

theorem budget (d R : ℕ) (hr : 0 < R) :
    ∃ A : ℕ, 0 < A ∧ ∀ (v : Slot (d+1)) (H t : ℕ), 0 < H →
      size v H ≤ 2^(d+1)*H → A*H ≤ v 0 → A*t ≤ v 0 →
      ∃ D : Slot (d+1), (∀ i, 0 < D i) ∧
        (R:ℝ)*(charge D (Fin.cons t (fun i : Fin d => v i.succ)) + 4*(volume D-1)) ≤ H := by
  let q := 2*R*(d+1)
  let C := 3*(q+1)^d*2^(d+1)
  let K := 8*R*C
  have hq : 0 < q := by unfold q; positivity
  have hC : 0 < C := by unfold C; positivity
  have hk : 0 < K := by unfold K; positivity
  refine ⟨K*q,by positivity,?_⟩
  intro v H t hh hs hH ht
  let D := tune v H K q
  let w : Slot (d+1) := Fin.cons t (fun i : Fin d => v i.succ)
  have hd := tune_pos hq v H K
  refine ⟨D,hd,?_⟩
  have hp : (2:ℝ)*R*charge D w ≤ H := by
    have h : (q:ℝ)*charge D w ≤ ((d+1:ℕ):ℝ)*H := rate hd (tune_price hh hk ht)
    unfold q at h
    push_cast at h
    apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < d+1)
    linarith only [h]
  have hv : (8:ℝ)*R*volume D ≤ H := by
    have hK : K*H ≤ v 0 :=
      (Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_right K hq)).trans hH
    have h : K * (∏ i, (D i + 1)) ≤ C*H :=
      (tune_size (q:=q) hh hK).trans ((Nat.mul_le_mul_left _ hs).trans_eq (by unfold C; ring))
    have h' : 8*R*(∏ i, (D i + 1)) ≤ H := by
      apply Nat.le_of_mul_le_mul_left _ hC
      exact le_trans (le_of_eq (by unfold K; ring)) h
    rw [volume_cast]
    exact_mod_cast h'
  change (R:ℝ)*(charge D w + 4*(volume D-1)) ≤ H
  linarith only [hp,hv,Nat.cast_nonneg (α:=ℝ) R]

end FixedRank.TailScale
