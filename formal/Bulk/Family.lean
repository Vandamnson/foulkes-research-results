import Bulk.Rates

/-! Specialize the corrected saddle bounds to the rank-three family
whose second and third parts are a² and a. -/
namespace FixedRank.BulkCheck
open Finset
variable {a B : ℕ} {u v w : ℝ}

private theorem off_grouped (a : ℕ) (u v w : ℝ) (f : ℕ → ℝ → ℝ) :
    (∑ k ∈ range a, ∑ i ∈ range (a-(k+1)+1), f i (cells (u+((k:ℝ)+1)*w) v i)) =
      off a (fun i j => f i (occ u v w i j)) := by
  unfold off
  refine sum_congr rfl fun k hk => ?_
  have hk' := mem_range.mp hk
  rw [show a-(k+1)+1 = a-k by omega]
  refine sum_congr rfl fun i _ => ?_
  apply congrArg (f i)
  rw [cells, occ, Nat.cast_add_one, add_right_comm u (((k:ℝ)+1)*w) ((i:ℝ)*v)]

theorem Saddle.off_count_bound (s : Saddle a B u v w) :
    (∑ k ∈ range a, countLine (a-(k+1)) (u+((k:ℝ)+1)*w) v) ≤ (a:ℝ) := by
  unfold countLine
  refine (off_grouped a u v w (fun _ x => x)).trans_le ?_
  rw [← s.third]
  unfold off
  refine sum_le_sum fun k _ => sum_le_sum fun i _ => ?_
  exact le_mul_of_one_le_left (s.pos i (k+1)).le (by simp)

theorem Saddle.repaired (s : Saddle a B u v w) (ha : 1 ≤ a) (hb : 24 ≤ B) :
    (B:ℝ)*u ≤ 4 ∧ 1/6 ≤ (a:ℝ)*v ∧ (a:ℝ)*v ≤ 3 := by
  have hb' : (24:ℝ) ≤ B := by exact_mod_cast hb
  have hw (k : ℕ) (_hk : k ∈ range a) : 0 < u+((k:ℝ)+1)*w :=
    add_pos_of_pos_of_nonneg s.hu (mul_nonneg (by positivity) s.hw)
  have hc : (B:ℝ)*1*a ≤ countLine a u v +
      ∑ k ∈ range a, countLine (a-(k+1)) (u+((k:ℝ)+1)*w) v := by
    have h0 : countLine a u v = line a (occ u v w) := by
      simp [countLine, line, cells, occ]
    rw [mul_one, h0, ← s.count]
    exact le_of_eq (congrArg (line a (occ u v w) + ·)
      (off_grouped a u v w (fun _ x => x)).symm)
  have he : firstLine a u v +
      (∑ k ∈ range a, firstLine (a-(k+1)) (u+((k:ℝ)+1)*w) v) = 1*(a:ℝ)^2 := by
    have h0 : firstLine a u v = line a (fun i j => i * occ u v w i j) := by
      simp [firstLine, line, cells, occ]
    rw [one_mul, h0, ← s.second]
    exact congrArg (line a (fun i j => i * occ u v w i j) + ·)
      (off_grouped a u v w (fun i x => (i:ℝ)*x))
  obtain ⟨hu, hv, hv'⟩ := rates (B := (B:ℝ)) (K := 1) (D := 1) (range a)
    (fun k => a-(k+1)) (fun k => u+((k:ℝ)+1)*w) ha zero_lt_one s.hu s.hv hw
    (by linarith only [hb']) (by linarith only [hb']) hc
    (by rw [one_mul]; exact s.off_count_bound) he
  exact ⟨by simpa using hu, by linarith only [hv], by linarith only [hv']⟩

end FixedRank.BulkCheck
