import LargeGap.Positive
import LargeGap.Many
import LargeGap.Split

/-! A bounded-ratio summand supplies a lower bound for the entire target. -/
namespace FixedRank.Universal

theorem long_strict (d : ℕ) :
    ∃ M : ℕ, 1 ≤ M ∧ ∀ K : ℕ, 0 < K → ∃ N : ℕ, ∀ a b : ℕ,
      N ≤ a → M*a ≤ b → b ≤ a^2 → ∀ l : Shape (d+2), IsShape a b l →
        a^2 ≤ K*l 2 → coeff a b l < coeff b a l := by
  let n := d+3
  let P := 3*n
  let J := (2*P+4)*n.factorial
  have hn : 3 ≤ n := by unfold n; omega
  have hJ : 2*P+4 ≤ J := Nat.le_mul_of_pos_right _ (Nat.factorial_pos _)
  have hJ0 : 0 < J := by omega
  have hd (i : Fin n) : i.val+1 ∣ J :=
    dvd_mul_of_dvd_right (Nat.dvd_factorial (by omega) i.isLt) _
  let M := 2*n*n*J + (J+1)
  have hM : J+1 ≤ M := Nat.le_add_left _ _
  obtain ⟨R,N,hN⟩ := positive_second (d+1)
  refine ⟨M,by omega,?_⟩
  intro K hK
  let L := 4*n*K
  have hL : 0 < L := Nat.mul_pos (by omega) hK
  obtain ⟨T,hT⟩ := many (d+2) J P L hJ hL
  refine ⟨L*J+L*R+N+T+2,?_⟩
  intro a b ha hb hb2 l hl h3
  have ha2 : a ≤ a^2 := by
    rw [pow_two]
    exact Nat.le_mul_of_pos_right _ (by omega)
  have hbig : (2*n*n*J)*a ≤ b :=
    (Nat.mul_le_mul_right a (Nat.le_add_right (2*n*n*J) (J+1))).trans hb
  have hsum : J*a+a ≤ b := by
    simpa only [Nat.add_mul,one_mul] using (Nat.mul_le_mul_right a hM).trans hb
  have hidx : (⟨2,by omega⟩ : Fin (d+3)) = 2 := by
    apply Fin.ext
    simp [Nat.mod_eq_of_lt (show 2 < d+3 by omega)]
  have hidx' : (⟨1,by omega⟩ : Fin (d+3)) = 1 := by
    apply Fin.ext
    simp
  have hsize : 4*n*K*J ≤ a^2 := (show L*J ≤ a by omega).trans ha2
  obtain ⟨m,μ,ν,hmm,hμ,hν,hs,hμs,hνs,hz,hrows,hν2⟩ :=
    split_shape hn hJ0 hK hd hsize hbig l hl.1 (hl.2.trans (Nat.mul_comm _ _))
      (by rw [hidx]; exact h3)
  rw [hidx'] at hν2
  have hνr : R ≤ ν 1 := Nat.le_of_mul_le_mul_left
    (((show L*R ≤ a by omega).trans ha2).trans hν2) hL
  have hu : IsShape (J*a) a (d:=d+2) μ := ⟨hμ,hμs⟩
  have hv : IsShape (b-J*a) a (d:=d+2) ν := ⟨hν,hνs⟩
  have hpos := hN a (b-J*a) (by omega) (by omega) ν hv hνr
  have hadd := Radial.Words.add_highest hu hv hpos
  rw [Nat.add_sub_of_le (by omega : J*a ≤ b),hs] at hadd
  have hsrc : (coeff a b l : ℝ) ≤ (a:ℝ)^(P*a) := Abundance.source_cap hl (by omega) hb2
  have htgt := hT a (by omega) μ m hmm hu hrows hz
  have hlt : coeff a b l < coeff (J*a) a μ := by exact_mod_cast hsrc.trans_lt htgt
  exact hlt.trans_le hadd

end FixedRank.Universal
