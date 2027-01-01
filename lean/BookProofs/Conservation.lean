/-
  Chapter 3: Local Multiset Conservation
  Zero-dependency Lean 4 formalization of Lemma 3.1.
-/

namespace BookProofs

/-- Finite-support multiset over alphabet `α` represented as a multiplicity function. -/
def Multiset (α : Type) : Type := α → Nat

namespace Multiset

def zero {α : Type} : Multiset α := fun _ => 0

def add {α : Type} (m₁ m₂ : Multiset α) : Multiset α :=
  fun a => m₁ a + m₂ a

theorem add_assoc {α : Type} (m₁ m₂ m₃ : Multiset α) :
    add (add m₁ m₂) m₃ = add m₁ (add m₂ m₃) := by
  funext a
  exact Nat.add_assoc (m₁ a) (m₂ a) (m₃ a)

theorem add_comm {α : Type} (m₁ m₂ : Multiset α) :
    add m₁ m₂ = add m₂ m₁ := by
  funext a
  exact Nat.add_comm (m₁ a) (m₂ a)

theorem zero_add {α : Type} (m : Multiset α) : add zero m = m := by
  funext a
  exact Nat.zero_add (m a)

theorem add_zero {α : Type} (m : Multiset α) : add m zero = m := by
  funext a
  exact Nat.add_zero (m a)

def listSum {α : Type} : List (Multiset α) → Multiset α
  | [] => zero
  | m :: ms => add m (listSum ms)

theorem listSum_append {α : Type} (xs ys : List (Multiset α)) :
    listSum (xs ++ ys) = add (listSum xs) (listSum ys) := by
  induction xs with
  | nil =>
      simp [listSum, zero_add]
  | cons x xs ih =>
      simp [listSum, ih, add_assoc]

end Multiset

/-- A multiset-labelled graph with an explicit vertex list and edge list. -/
structure LabelledGraph (α V : Type) where
  vertices : List V
  edges : List (V × V)
  label : V → Multiset α

/-- Total multiset of labels across all vertices of `G`. -/
def totalLabel {α V : Type} (G : LabelledGraph α V) : Multiset α :=
  Multiset.listSum (G.vertices.map G.label)

/-- An unguarded expansion rule replacing a single vertex by a subgraph `rhs`. -/
structure ExpansionRule (α W : Type) where
  lhs : Multiset α
  rhsVertices : List W
  rhsEdges : List (W × W)
  label : W → Multiset α
  alloc : Multiset.listSum (rhsVertices.map label) = lhs

/-- Split a graph's vertex list into `before ++ [v] ++ after` around the expanded vertex `v`. -/
structure FocusedVertex (α V : Type) where
  before : List V
  target : V
  after : List V
  edges : List (V × V)
  label : V → Multiset α

def FocusedVertex.toGraph {α V : Type} (F : FocusedVertex α V) : LabelledGraph α V where
  vertices := F.before ++ [F.target] ++ F.after
  edges := F.edges
  label := F.label

/-- Apply `r` at `F.target`, replacing it with `r.rhsVertices` inside `Sum V W`. -/
def applyRule {α V W : Type} (F : FocusedVertex α V) (r : ExpansionRule α W) :
    LabelledGraph α (Sum V W) where
  vertices :=
    (F.before.map Sum.inl) ++ (r.rhsVertices.map Sum.inr) ++ (F.after.map Sum.inl)
  edges :=
    (F.edges.map (fun (u, v) => (Sum.inl u, Sum.inl v))) ++
      (r.rhsEdges.map (fun (u, v) => (Sum.inr u, Sum.inr v)))
  label
    | Sum.inl v => F.label v
    | Sum.inr w => r.label w

/--
  Lemma 3.1 (Local Multiset Conservation):
  If `F.label F.target = r.lhs` and `r.alloc` partitions `r.lhs` across `r.rhsVertices`,
  then the total multiset label after applying `r` equals the total multiset label before.
-/
theorem expansion_preserves_total_label
    {α V W : Type} (F : FocusedVertex α V) (r : ExpansionRule α W)
    (h : F.label F.target = r.lhs) :
    totalLabel (applyRule F r) = totalLabel F.toGraph := by
  simp only [totalLabel, applyRule, FocusedVertex.toGraph, List.map_append, List.map_map,
    Function.comp_def, Multiset.listSum_append]
  rw [r.alloc, ← h]
  simp [Multiset.listSum, Multiset.add_zero]

end BookProofs
