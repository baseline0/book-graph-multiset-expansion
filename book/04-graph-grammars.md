# 4. Hybrid Multiset-Guarded Graph Grammars

This chapter locks in the book's core rewriting model: **HRG-style boundary tentacles** handle external graph reconnection, while **multiset labels act as an NLC-style production guard**.

---

## 4.1 Formal Definition

Let $\Sigma$ be a finite alphabet of element symbols, and let $\mathcal{M}(\Sigma) = \mathbb{N}^\Sigma$ denote the set of finite multisets over $\Sigma$.

A **multiset-labelled graph with boundary ports** is a tuple:
$$G = (V, E, \mu, \partial)$$
where:
- $(V, E)$ is a finite undirected (or directed) graph,
- $\mu : V \to \mathcal{M}(\Sigma)$ assigns a multiset to each vertex, and
- $\partial : E \to (V \times P) \times (V \times P)$ (or an explicit port map on each vertex $v$) tracks **boundary tentacles** $P = \{1, \dots, k\}$ where external edges attach.

A **hybrid expansion production** is a triple $p = (M_{\text{guard}}, H, \beta)$ where:
1. $M_{\text{guard}} \in \mathcal{M}(\Sigma)$ is the **multiset guard** (eligibility condition: $p$ can fire at $v$ iff $M_{\text{guard}} \subseteq \mu(v)$),
2. $H = (V_H, E_H, \mu_H)$ is the **inserted subgraph** with local multiset assignments $\mu_H : V_H \to \mathcal{M}(\Sigma)$, and
3. $\beta : P \to V_H$ is the **tentacle attachment map** specifying which vertex in $H$ inherits each external boundary tentacle of $v$.

Eligibility requires the pointwise guard condition.

<!-- eq:CH4-E01 -->
$$M_{\text{guard}} \subseteq \mu(v).$$

### Rewriting Step ($G \Rightarrow_p G'$)

When $p = (M_{\text{guard}}, H, \beta)$ fires on a vertex $v \in V$:
1. **Consume guard:** Compute the residual multiset $M_{\text{rem}} = \mu(v) - M_{\text{guard}}$.
2. **Replace & insert:** Remove $v$ and insert a fresh copy of $H$. Assign $M_{\text{rem}}$ to the designated root/anchor vertex $r = \beta(1)$ (or keep $v$ as the anchor carrying $M_{\text{rem}}$).
3. **Reconnect tentacles:** Every external edge incident to $v$ on boundary port $j \in P$ is reattached to $\beta(j) \in V_H$.

> **Design separation:** The multiset $\mu(v)$ decides *which* production is eligible, while $\beta$ decides *how* the subgraph wires into the surrounding graph.

The attachment map has the following type.

<!-- eq:CH4-E03 -->
$$\beta : P \to V_H.$$

---

## 4.2 Worked Example: Expanding a Root Node into a Bridged Motif

Suppose $v_0$ sits between two external neighbors $u_{\text{in}}$ (attached at port `in`) and $u_{\text{out}}$ (attached at port `out`), with:
$$\mu(v_0) = \{a^2, b, c\}$$

Consider a production $p$ with guard $M_{\text{guard}} = \{a, b\}$, inserting a 2-vertex bridge $H = (\{x, y\}, \{(x, y)\})$ with $\mu_H(x) = \{a\}$, $\mu_H(y) = \{b\}$, and tentacle map $\beta(\text{in}) = x$, $\beta(\text{out}) = y$:

```text
Before:
  u_in --[in]-- ( v0 : {a,a,b,c} ) --[out]-- u_out

Fire p (guard {a,b} <= {a,a,b,c}, remainder {a,c} stays on anchor x):
  u_in --[in]-- ( x : {a,a,c} ) --- ( y : {b} ) --[out]-- u_out
```

Notice:
- Total multiset count across the graph is conserved: $\{a, a, c\} \uplus \{b\} = \{a^2, b, c\}$.
- External connectivity between $u_{\text{in}}$ and $u_{\text{out}}$ is preserved through the new edge $(x, y)$ via $\beta$.

---

## 4.3 Two Core Invariants

### Invariant 1 (Multiset Conservation)
If a production $p = (M_{\text{guard}}, H, \beta)$ satisfies $\sum_{w \in V_H} \mu_H(w) = M_{\text{guard}}$ (a **conservative partition**), then every rewrite step $G \Rightarrow_p G'$ preserves the global multiset sum:
<!-- eq:CH4-E02 -->
$$\sum_{w \in V(G')} \mu'(w) = \sum_{v \in V(G)} \mu(v).$$

*Proof sketch.* Replacing $v$ removes $\mu(v)$ and adds $(\mu(v) - M_{\text{guard}}) + \sum_{w \in V_H} \mu_H(w) = \mu(v)$. $\square$

### Same-vertex rewrites and residual anchors

Disjoint guard multiplicities alone do not imply commutation. The rewrite
removes its target, so a second same-vertex rewrite needs an explicit policy
for following a residual anchor. Under the policy of following the first
production's designated anchor, the [counterexample](../docs/cso-same-target.md)
gives different outgoing degrees at the uniquely labelled vertex in the two
orders. Both orders conserve labels. Stronger attachment-composition
conditions remain an open question.

---

## 4.4 Runnable Companion

See [examples/hybrid_hrg_expansion.py](../examples/hybrid_hrg_expansion.py) and [tests/unit/test_hybrid_hrg_expansion.py](../tests/unit/test_hybrid_hrg_expansion.py) for the executable implementation of `HybridGraph`, `Production`, `expand_with_tentacles()`, and multiset conservation assertions.

---

## 4.5 Open Problems

1. **Forbidden Induced Subgraph Characterization:** Given a finite set of conservative productions $\mathcal{P}$, when is the generated graph language $\mathcal{L}(G_0, \mathcal{P})$ characterizable by a finite list of minimal forbidden induced subgraphs?
2. **Non-Conservative Growth:** When $\sum_{w \in V_H} \mu_H(w) \supsetneq M_{\text{guard}}$ (catalytic duplication), what algebraic condition on $(\mathcal{P}, \beta)$ prevents unbounded degree blow-up?
3. **Rule Induction:** Given a corpus of workflow DAGs (Chapter 6), can minimal $(M_{\text{guard}}, H, \beta)$ productions be learned while preserving confluence?


### Guarded conservation and its boundary

For a valid rewrite, let \(O\) be the total outside the target,
\(M\) its label, \(G\) the guard and \(A\) the sum of inserted
labels. When \(G \subseteq M\), the new total is
\(O + (M-G) + A\). Thus \(A=G\) gives conservation, \(A \subseteq G\)
gives a contractive bound, and \(G \subseteq A\) gives an expansive
bound. Inclusion is pointwise. Fresh vertex IDs and a valid residual
anchor are required by the Python implementation. Port reconnection is
checked separately in finite examples.

The [verification note](../docs/guarded-expansion-verification.md) links the
Lean statements and Python tests and records their limits. The arithmetic
proofs do not establish connectivity or correctness of Python graph mutation.

### Tentacle rewiring and topology

The [structural verification packet](../docs/cso-tentacle-structure.md)
specifies endpoint routing and port typing separately from the label
accounting in CH4-E02. The Lean typing theorem assumes compatible attachment
types. A conservative rewrite can disconnect a path when its inserted
subgraph is disconnected. Connectivity requires a separate argument.

#### Undirected connectivity under a connected insertion

Suppose the host is connected in its undirected projection, the insertion is
nonempty and connected, and every incident port has a valid attachment in the
insertion. Keep all old edges, rerouting each target incidence to its attachment,
and add the insertion's edges. Then the result is connected in its undirected
projection. Parallel edges and loops are allowed.

To see why, choose an inserted vertex as an anchor. Represent the removed host
vertex by that anchor and each remaining vertex by itself. Every old edge lifts
to a walk between its representatives: travel within the insertion to its
attachment points as needed. A host walk therefore lifts to a result walk.
All inserted vertices are reachable from the anchor. The Lean theorem
`BookProofs.rewire_connected` formalizes this argument.

The condition is sufficient, not necessary. An outside path can connect
otherwise disconnected insertion components. Directed reachability and label
conservation are separate properties.

#### Distinct-vertex commutation

For two successful rewrites at distinct vertices, fixed attachments and
disjoint fresh allocations make the rewrites independent when neither
rewrite changes the other's target. Compare labels by vertex ID and edges
as port-labelled multisets. Each old incidence is redirected at most once;
inserted incidences remain untouched by the other rewrite. The order of the
edge lists can differ.

The [CSO packet](../docs/cso-distinct-commutation.md) records the indexed-edge
and fixed-vertex-patch Lean results, the finite Python witnesses and the
collision counterexample. Same-vertex confluence remains open.

#### A sufficient same-target routing policy

If the second rewrite follows the residual anchor, commutation can be recovered
under a restrictive routing policy. Require the original label to contain the
sum of both guards, disjoint fresh allocations, and both rules to route every
relevant host or inserted-anchor port back to their respective anchor.
After identifying the two possible final anchors, the labels and port-labelled
edge multisets agree. This condition is sufficient, not necessary.

The [CSO note](../docs/cso-anchor-coherent-composition.md) gives the argument
and bounded Python witnesses. Lean now proves the indexed-edge result after
identifying the two final anchors, and the pointwise guard-budget arithmetic.
These statements model fixed routing on a common carrier. They do not verify
Python mutation or establish arbitrary same-target confluence.

For anchor multiplicities, let M be the original count, g and h the two
guard counts, and i and j the two inserted-anchor counts. If g + h ≤ M,
the final anchor count in either order is

<!-- eq:CH4-E04 -->
$$
M - g - h + i + j
$$

The guard-sum condition ensures the second guard succeeds even if the first
insertion contributes no labels. Other inserted vertices keep their labels.
The edge theorem compares indexed origins and preserves ports. A fresh
canonical anchor name is needed when interpreting identification as graph
isomorphism.
