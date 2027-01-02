/- Scoped same-target composition. The residual anchor is followed explicitly. -/
import BookProofs.DistinctCommutation
import BookProofs.GuardedConservation

namespace BookProofs

/-- Identify the two possible final residual anchors with a common name. -/
def identifyAnchors {V : Type} [DecidableEq V] (a b z x : V) : V :=
  if x = a ∨ x = b then z else x

/-- Route to a constant anchor, as required by the restricted routing policy. -/
def toAnchor {V : Type} [DecidableEq V] (target anchor x : V) : V :=
  if x = target then anchor else x

theorem identify_anchor {V : Type} [DecidableEq V] (a b z : V) :
    identifyAnchors a b z a = z ∧ identifyAnchors a b z b = z := by
  simp [identifyAnchors]

/-- Redirecting an anchor to the other anchor is invisible after identification. -/
theorem identify_redirect {V : Type} [DecidableEq V] (a b z x : V) :
    identifyAnchors a b z (toAnchor a b x) = identifyAnchors a b z x := by
  by_cases h : x = a
  · subst x
    simp [toAnchor, identifyAnchors]
  · simp [toAnchor, h]

theorem identify_redirect_rev {V : Type} [DecidableEq V] (a b z x : V) :
    identifyAnchors a b z (toAnchor b a x) = identifyAnchors a b z x := by
  by_cases h : x = b
  · subst x
    simp [toAnchor, identifyAnchors]
  · simp [toAnchor, h]

/-- A host incidence follows the residual anchor in either order. -/
theorem same_target_endpoint_coherent {V : Type} [DecidableEq V] (v a b z x : V)
    (_av : a ≠ v) (_bv : b ≠ v) :
    identifyAnchors a b z (toAnchor a b (toAnchor v a x)) =
      identifyAnchors a b z (toAnchor b a (toAnchor v b x)) := by
  rw [identify_redirect, identify_redirect_rev]
  by_cases h : x = v
  · subst x
    simp [toAnchor, identifyAnchors]
  · simp [toAnchor, h]

/-- Inserted p-edges are redirected if p runs first. The converse holds for q.
    The quotient only identifies the residual anchors, and preserves ports. -/
def mapPortEdge {V W P : Type} (f : V → W) (e : PortEdge V P) : PortEdge W P :=
  ⟨f e.source, e.sourcePort, f e.target, e.targetPort⟩

theorem same_target_host_edge_coherent {V P : Type} [DecidableEq V] (v a b z : V)
    (av : a ≠ v) (bv : b ≠ v) (e : PortEdge V P) :
    mapPortEdge (fun x => identifyAnchors a b z (toAnchor a b (toAnchor v a x))) e =
      mapPortEdge (fun x => identifyAnchors a b z (toAnchor b a (toAnchor v b x))) e := by
  cases e with
  | mk s sp t tp =>
    simp only [mapPortEdge]
    rw [same_target_endpoint_coherent v a b z s av bv,
        same_target_endpoint_coherent v a b z t av bv]

theorem same_target_inserted_edge_coherent {V P : Type} [DecidableEq V] (a b z : V)
    (e : PortEdge V P) :
    mapPortEdge (fun x => identifyAnchors a b z (toAnchor a b x)) e =
      mapPortEdge (identifyAnchors a b z) e := by
  cases e with
  | mk s sp t tp =>
    simp only [mapPortEdge]
    rw [identify_redirect, identify_redirect]

theorem same_target_inserted_edge_coherent_rev {V P : Type} [DecidableEq V] (a b z : V)
    (e : PortEdge V P) :
    mapPortEdge (fun x => identifyAnchors a b z (toAnchor b a x)) e =
      mapPortEdge (identifyAnchors a b z) e := by
  cases e with
  | mk s sp t tp =>
    simp only [mapPortEdge]
    rw [identify_redirect_rev, identify_redirect_rev]

/-- One coordinate of a guarded residual update. -/
def residualStep (m g i : Nat) : Nat := m - g + i

/-- The joint guard budget suffices for both orders and the same final count.
    Apply pointwise to label multiplicities. -/
theorem residual_steps_coherent (m gp gq ip iq : Nat) (budget : gp + gq ≤ m) :
    gq ≤ residualStep m gp ip ∧ gp ≤ residualStep m gq iq ∧
    residualStep (residualStep m gp ip) gq iq =
      residualStep (residualStep m gq iq) gp ip := by
  unfold residualStep
  omega

/-- The edge-origin statement for the two orders, after identifying their
    final anchors. Indexed edges preserve multiplicity. Insertions are fixed
    on a common carrier; their non-anchor vertices are not rewritten. -/
theorem same_target_edges_coherent {V E F G P : Type} [DecidableEq V]
    (v a b z : V) (av : a ≠ v) (bv : b ≠ v)
    (old : E → PortEdge V P) (insP : F → PortEdge V P) (insQ : G → PortEdge V P)
    (i : (E ⊕ F) ⊕ G) :
    mapPortEdge (identifyAnchors a b z)
      (expandEdges a (fun _ => b) (expandEdges v (fun _ => a) old insP) insQ i) =
    mapPortEdge (identifyAnchors a b z)
      (expandEdges b (fun _ => a) (expandEdges v (fun _ => b) old insQ) insP
        (swapOrigins i)) := by
  rcases i with ((e | f) | g)
  · cases h : old e with
    | mk s sp t tp =>
      simp only [expandEdges, swapOrigins, h, mapPortEdge, redirectEdge]
      change PortEdge.mk (identifyAnchors a b z (toAnchor a b (toAnchor v a s))) sp
          (identifyAnchors a b z (toAnchor a b (toAnchor v a t))) tp =
        PortEdge.mk (identifyAnchors a b z (toAnchor b a (toAnchor v b s))) sp
          (identifyAnchors a b z (toAnchor b a (toAnchor v b t))) tp
      rw [same_target_endpoint_coherent v a b z s av bv,
          same_target_endpoint_coherent v a b z t av bv]
  · cases h : insP f with
    | mk s sp t tp =>
      simp only [expandEdges, swapOrigins, h, mapPortEdge, redirectEdge]
      change PortEdge.mk (identifyAnchors a b z (toAnchor a b s)) sp
          (identifyAnchors a b z (toAnchor a b t)) tp =
        PortEdge.mk (identifyAnchors a b z s) sp (identifyAnchors a b z t) tp
      rw [identify_redirect, identify_redirect]
  · cases h : insQ g with
    | mk s sp t tp =>
      simp only [expandEdges, swapOrigins, h, mapPortEdge, redirectEdge]
      change PortEdge.mk (identifyAnchors a b z s) sp (identifyAnchors a b z t) tp =
        PortEdge.mk (identifyAnchors a b z (toAnchor b a s)) sp
          (identifyAnchors a b z (toAnchor b a t)) tp
      rw [identify_redirect_rev, identify_redirect_rev]

end BookProofs
