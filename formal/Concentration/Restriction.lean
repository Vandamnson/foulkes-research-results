import Concentration.Monomials
import Concentration.Zero

/-! Keep the larger transverse alphabet when the degree ceiling is lowered.
The additional labels give zero-weight cells, so every positive-size
occurrence of such a cell drops out of the character. -/
namespace FixedRank.Concentration
open Finset
noncomputable section
variable {d n g : ℕ}

def betaEmbedding (h : n ≤ g) : Beta d n ↪ Beta d g where
  toFun β := ⟨fun i => Fin.castLE (Nat.succ_le_succ h) (β.val i),
    β.property.1, β.property.2.trans h⟩
  inj' := by
    intro β γ he
    apply Subtype.ext
    funext i
    apply Fin.ext
    exact congrArg (fun b : Beta d g => (b.val i).val) he

private def narrow (β : Beta d g) (hd : betaDegree β ≤ n) : Beta d n :=
  ⟨fun i => ⟨(β.val i).val, Nat.lt_succ_of_le
    ((single_le_sum (f := fun j => (β.val j).val) (fun _ _ => Nat.zero_le _) (mem_univ i)).trans hd)⟩,
    β.property.1, hd⟩

private theorem degree_embed (h : n ≤ g) (o : Option (Beta d n)) :
    deg betaDegree (o.map (betaEmbedding h)) = deg betaDegree o := by
  cases o <;> rfl

private theorem amp_embed (h : n ≤ g) (y : Fin d → ℝ) (o : Option (Beta d n)) :
    amp (betaAmp y) (o.map (betaEmbedding h)) = amp (betaAmp y) o := by
  cases o <;> rfl

private theorem ext_cell {ι : Type*} {t : ι → ℕ} {x y : Cells n t}
    (ho : x.1 = y.1) (hv : x.2.val = y.2.val) : x = y := by
  obtain ⟨o,i⟩ := x
  obtain ⟨p,j⟩ := y
  change o = p at ho
  subst p
  exact congrArg (Sigma.mk o) (Fin.ext hv)

def cellEmbedding (h : n ≤ g) : Cells n (@betaDegree d n) ↪ Cells n (@betaDegree d g) where
  toFun c := ⟨c.1.map (betaEmbedding h), ⟨c.2.val, by rw [degree_embed]; exact c.2.isLt⟩⟩
  inj' := by
    intro x y he
    apply ext_cell
    · exact Option.map_injective (betaEmbedding h).injective (congrArg Sigma.fst he)
    · exact congrArg (fun z : Cells n (@betaDegree d g) => z.2.val) he

theorem cellWeight_embedding (h : n ≤ g) (q : ℝ) (y : Fin d → ℝ)
    (c : Cells n (@betaDegree d n)) :
    cellWeight n q (betaAmp y) betaDegree (cellEmbedding h c) =
      cellWeight n q (betaAmp y) betaDegree c := by
  change (if deg betaDegree (c.1.map (betaEmbedding h)) ≤ n then
    amp (betaAmp y) (c.1.map (betaEmbedding h)) else 0) * q^c.2.val = _
  rw [degree_embed, amp_embed]
  rfl

theorem mem_cellEmbedding (h : n ≤ g) (z : Cells n (@betaDegree d g))
    (hd : deg betaDegree z.1 ≤ n) : z ∈ Set.range (cellEmbedding (d := d) h) := by
  obtain ⟨o,j⟩ := z
  cases o with
  | none => exact ⟨⟨none, j⟩, rfl⟩
  | some β =>
    let β' := narrow β hd
    have he : betaEmbedding h β' = β := Subtype.ext (funext fun _ => Fin.ext rfl)
    let z' : Cells n (@betaDegree d n) := ⟨some β', ⟨j.val, j.isLt⟩⟩
    exact ⟨z', ext_cell (congrArg some he) rfl⟩

theorem cellWeight_outside (h : n ≤ g) (q : ℝ) (y : Fin d → ℝ)
    (z : Cells n (@betaDegree d g)) (hz : z ∉ Set.range (cellEmbedding (d := d) h)) :
    cellWeight n q (betaAmp y) betaDegree z = 0 := by
  have hd : ¬ deg betaDegree z.1 ≤ n := fun hn => hz (mem_cellEmbedding h z hn)
  rw [cellWeight, ite_eq_right hd, zero_mul]

theorem charSum_restrict (h : n ≤ g) (q : ℝ) (y : Fin d → ℝ) (a : ℕ) :
    charSum (cellWeight n q (betaAmp y) (@betaDegree d g)) a =
      charSum (@letterWeight d n q y) a := by
  let w := cellWeight n q (betaAmp y) (@betaDegree d g)
  let e := cellEmbedding (d := d) h
  have he : w ∘ e = (@letterWeight d n q y) ∘ lettersEquiv d n := by
    funext c
    exact (cellWeight_embedding h q y c).trans (letterWeight_equiv q y c).symm
  calc
    _ = charSum (w ∘ e) a := charSum_extend_zero e w a (cellWeight_outside h q y)
    _ = _ := by rw [he, charSum_equiv]

end
end FixedRank.Concentration
