import BinaryLift.Tests
import BinaryLift.Paths

namespace FixedRank.BinaryLift
open Finset Radial.Words DegreePad AnchorClasses BinaryBridge
noncomputable section
variable {a n d B r : ℕ}

def twist (n B : ℕ) := 6*B + 4*n*(n+12)

theorem area (ha : a = n+12) (hd : d + 8*(n+12) = B) :
    a*B = n*d + 2*twist n B := by
  rw [ha,← hd,twist]
  ring

theorem assembled_degrees {A : List (Position n × Position n)} (hA : Fills B A)
    {p : Path d n r} {E : List (ℕ × ℕ)} {U : List ℕ}
    (h : Edges d 0 p.val.val [] E U) (hd : d + 8*(n+12) = B) :
    maskDeg + (ends A + pathDeg n E U) + probeDeg = (fun _ : Position n => B) := by
  funext i
  simp only [Pi.add_apply,path_degrees (p:=p) h]
  have hi : ends A i + (maskDeg i + probeDeg i) = base B i := hA.degrees i
  unfold base at hi
  split <;> split at hi <;> omega

theorem assembled_shape (ha : a = n+12) (hd : d + 8*(n+12) = B)
    {l : Shape 1} (hl : IsShape a B l) (hl1 : l 1 = r + twist n B)
    {A : List (Position n × Position n)} (hA : Fills B A)
    {p : Path d n r} {E : List (ℕ × ℕ)} {U : List ℕ}
    (h : Edges d 0 p.val.val [] E U) :
    maskSize n • colShape 1 2 +
      (A.length • colShape 1 2 + (E.length • colShape 1 2 + U.length • colShape 1 1)) +
      probeSize n • colShape 1 2 = l := by
  have ht : A.length + (maskSize n + probeSize n) = twist n B := hA.total
  have hs := hl.2
  rw [Fin.sum_univ_two,area ha hd] at hs
  have he : E.length = r := h.size.trans p.val.property.2.2
  have hu := path_size (p:=p) h
  funext i
  have hi : i = 0 ∨ i = 1 := (show ∀ j : Fin 2, j = 0 ∨ j = 1 by decide) i
  have h20 : colShape 1 2 0 = 1 := rfl
  have h21 : colShape 1 2 1 = 1 := rfl
  have h10 : colShape 1 1 0 = 1 := rfl
  have h11 : colShape 1 1 1 = 0 := rfl
  simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul]
  rcases hi with rfl | rfl
  · rw [h20,h10]
    omega
  · rw [h21,h11]
    omega

theorem assemble (u : Position n ≃ Fin a) (ha : a = n+12) (hd : d + 8*(n+12) = B)
    {l : Shape 1} (hl : IsShape a B l) (hl1 : l 1 = r + twist n B)
    {A : List (Position n × Position n)} (hA : Fills B A)
    {p : Path d n r} {E : List (ℕ × ℕ)} {U : List ℕ}
    (h : Edges d 0 p.val.val [] E U) (e : Tests n) :
    Lift u l (fun _ => B) (fun x =>
      delta x * (DegreePad.pad A x * pathValue x E) * probe x (fun i => e i)) := by
  have H := ((selector u).mul ((pairs u A).mul (path_lift u E U))).mul (probe_lift u e)
  rw [assembled_degrees hA (p:=p) h hd,assembled_shape ha hd hl hl1 hA (p:=p) h] at H
  exact H

end
end FixedRank.BinaryLift
