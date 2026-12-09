import FreeLayer.Blocks
import FirstStrip.Four
import Square.Decomposition

namespace FixedRank.FirstStrip
open FreeLayer

theorem three_two : 0 < block 3 2 2 2 := by
  let l : Shape 2 := fun _ => 2
  have hl : IsShape 3 2 l := ⟨fun _ _ _ => le_rfl,by simp [l]⟩
  have he : Square.AllEven l := fun _ => ⟨1,rfl⟩
  have h := block_full (a:=2) hl (by decide : (2:ℕ) < 2+2)
  rw [Square.square_coeff _ _ hl,ite_eq_left he] at h
  exact Int.ofNat_lt.mp (show (0:ℤ) < _ from h.symm ▸ (by decide : (0:ℤ) < 1))

theorem two_two : 0 < block 2 2 2 0 := by
  let l : Shape 2 := ![2,2,0]
  have hl : IsShape 2 2 l := by
    refine ⟨?_,?_⟩
    · intro i j hij
      fin_cases i <;> fin_cases j <;> first | decide | exact False.elim (by revert hij; decide)
    · rw [Fin.sum_univ_three]
      rfl
  have he : Square.AllEven l := by
    intro i
    fin_cases i <;> first | exact ⟨1,rfl⟩ | exact ⟨0,rfl⟩
  have h := block_full (a:=1) hl (by decide : (2:ℕ) < 2+2)
  rw [Square.square_coeff _ _ hl,ite_eq_left he] at h
  exact Int.ofNat_lt.mp (show (0:ℤ) < _ from h.symm ▸ (by decide : (0:ℤ) < 1))

theorem three_four : 0 < block 3 4 4 4 := by
  have hl : IsShape 3 4 (d:=2) (fun _ => 4) := ⟨fun _ _ _ => le_rfl,by simp⟩
  exact Int.ofNat_lt.mp (by rw [block_full (a:=2) hl (by decide)]; exact fourth)

theorem augment {n m u g : ℕ} (i j k : ℕ) (hn : 4 ≤ n) :
    block m n (u+g) u ≤
    block (m+i*3+j*3+k*2) n (u+g+i*2+j*4+k*2) (u+i*2+j*4) := by
  have ht := three_two.trans_le (block_raise _ _ _ (show 2 ≤ n by omega))
  have hf := three_four.trans_le (block_raise _ _ _ hn)
  have hb := two_two.trans_le (block_raise _ _ _ (show 2 ≤ n by omega))
  refine (block_add_many _ _ _ i ht).trans ((block_add_many _ _ _ j hf).trans ?_)
  simpa using block_add_many (m+i*3+j*3) (u+g+i*2+j*4) (u+i*2+j*4) k hb

end FixedRank.FirstStrip
