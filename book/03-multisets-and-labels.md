# 3. Multisets as Node State and Rewrite Triggers

In Chapter 2 we saw that collapsing adjacent nodes eventually reduces a connected graph to a single vertex. To reverse that process without losing structural memory, we equip each vertex with a **multiset** of element symbols.

---

## 3.1 Multisets and Total Graph Label

Let $\Sigma$ be a finite alphabet of element symbols. A **multiset** over $\Sigma$ is a function
$$M : \Sigma \to \mathbb{N}$$
assigning a finite multiplicity $M(a) \in \mathbb{N}$ to each symbol $a \in \Sigma$. Multiset union (sum) $\uplus$ adds multiplicities pointwise:
<!-- eq:CH3-E01 -->
$$(M_1 \uplus M_2)(a) = M_1(a) + M_2(a).$$

For a finite multiset-labelled graph $G = (V, E, \mu)$ with vertex labelling $\mu : V \to \mathcal{M}(\Sigma)$, the **total label multiset** of $G$ is the multiset sum over all vertices:
$$L(G) = \sum_{u \in V} \mu(u).$$

---

## 3.2 Local Multiset Conservation

Before introducing guarded productions and boundary tentacles in Chapter 4, we isolate the core accounting invariant for a single unguarded replacement step.

> **Lemma 3.1 (Local Multiset Conservation).**
> Let $v \in V(G)$ be a vertex labelled by multiset $M = \mu(v)$. Suppose an expansion rule $r$ replaces $v$ with a subgraph $H = (V_H, E_H)$ equipped with vertex labels $\ell : V_H \to \mathcal{M}(\Sigma)$ that **partition** $M$:
> $$\sum_{w \in V_H} \ell(w) = M.$$
> Let $G'$ be the resulting graph with $V(G') = (V(G) \setminus \{v\}) \sqcup V_H$ and $\mu'(u) = \mu(u)$ for $u \in V(G) \setminus \{v\}$, $\mu'(w) = \ell(w)$ for $w \in V_H$. Then the total multiset of labels in the graph is unchanged:
> <!-- eq:CH3-E02 -->
> $$L(G') = L(G).$$

*Proof.* Split the vertex sum of $G$ at $v$, and split the vertex sum of $G'$ into the untouched vertices $V(G) \setminus \{v\}$ and the inserted vertices $V_H$:
$$L(G') = \sum_{u \in V(G) \setminus \{v\}} \mu(u) + \sum_{w \in V_H} \ell(w) = \sum_{u \in V(G) \setminus \{v\}} \mu(u) + M = \sum_{u \in V(G)} \mu(u) = L(G). \qquad \square$$

### Why this lemma comes first

1. **Exact accounting:** Any rule that silently duplicates symbols or drops multiplicities violates $\sum_{w \in V_H} \ell(w) = M$ and fails immediately.
2. **Locality:** We never have to inspect the rest of $G$ to verify that $r$ is conservative—checking $\sum_{w \in V_H} \ell(w) = M$ on $r$ alone suffices.
3. **Composable:** Global conservation across any sequence of conservative expansions follows by induction on the rewrite sequence.
4. **Bridge to Chapter 4:** When a guarded rule $p = (M_{\text{guard}}, H, \beta)$ fires at $v$ with $\mu(v) = M_{\text{guard}} \uplus M_{\text{rem}}$, it reduces to Lemma 3.1 by allocating $M_{\text{rem}}$ to the designated anchor vertex in $V_H$.

---

## 3.3 Formal and Executable Slice

- **Lean 4 formalization:** [lean/BookProofs/Conservation.lean](../lean/BookProofs/Conservation.lean) defines `ExpansionRule` and proves `expansion_preserves_total_label` (plus contractive/expansive bounds).
- **Python verification:** [tests/unit/test_local_multiset_conservation.py](../tests/unit/test_local_multiset_conservation.py) constructs small expansions and asserts local allocation and global label bounds.
- **Taxonomy:** [book/sections/expansion-taxonomy.md](sections/expansion-taxonomy.md) classifies conservative, contractive, expansive, and mixed regimes alongside coverage, operator algebra, and element roles.
