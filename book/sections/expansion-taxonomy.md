# Faceted Taxonomy of Multiset-Labelled Expansions

> **Modular section** (see [book/outline.yaml](../outline.yaml)).  
> **Placement:** Axes 1–3 and 6 belong to **Chapter 3** (pure multiset operators $O_P : \mathcal{M}(\Sigma) \to \mathcal{M}(\Sigma)$); Axes 4–5 and the 6-tuple rule signature belong to **Chapter 4** (graph attachment $\beta$ and rewrite dynamics).

Treat expansion operators as a **faceted taxonomy**, not a single hierarchy. Coverage, arithmetic direction, context sensitivity, timing, and element roles vary independently, giving a clean vocabulary without forcing every rule into one rigid branch.

---

## Axis 1: Conservation Regime (Chapter 3)

The most fundamental distinction compares the total multiset allocated across the inserted subgraph $H$ against the consumed vertex multiset $M$:

| Class | Condition | Global Effect | Meaning |
|---|---|---|---|
| **Conservative** | $\sum_{w \in V(H)} \ell(w) = M$ | $L(G') = L(G)$ | Every element is preserved with multiplicity |
| **Contractive** | $\sum_{w \in V(H)} \ell(w) \subsetneq M$ | $L(G') \le L(G)$ | Some elements are consumed or discarded |
| **Expansive** | $M \subsetneq \sum_{w \in V(H)} \ell(w)$ | $L(G) \le L(G')$ | New elements are created |
| **Mixed** | Neither subset relation holds | Incomparable | Some elements are consumed while others are created |

**Conservative** is the baseline (Lemma 3.1). **Contractive** and **expansive** are the two pure monotonic directions (proved in [lean/BookProofs/Conservation.lean](../../lean/BookProofs/Conservation.lean)), where $\le$ denotes **pointwise multiset inclusion** ($\forall a \in \Sigma,\, L(G')(a) \le L(G)(a)$), not numeric cardinality $|L(G')| \le |L(G)|$. **Mixed** arises when both occur in one rule or across a staged sequence.

---

## Axis 2: Coverage (Chapter 3)

Coverage asks whether the operator touches every element of $M$ or only a selected subset, distinct from whether a rule-level precondition allows firing at all:

- **Universal (element-level):** The operator applies to every element of $M$.
- **Selective (element-level):** The operator applies only to elements satisfying a predicate $P$; untouched elements pass through unchanged.
- **Conditional (rule-level precondition):** The rule fires only if $M$ contains a required submultiset $M_{\text{guard}} \le M$ (when it fires, the operator itself may still be universal or selective).

Coverage is orthogonal to conservation: a selective rule can be conservative if untouched elements pass through unchanged, or contractive if they are dropped. Separating selection from action:

<!-- eq:CH3-E03 -->
$$O_P(M) = \biguplus_{a \in M} \begin{cases} O(a) & \text{if } P(a) \\ \{a\} & \text{otherwise.} \end{cases}$$

---

## Axis 3: Operator Algebra (Chapter 3)

Local arithmetic of the operator on an element $a \in \Sigma$:

- **Identity:** $O(a) = \{a\}$.
- **Reduction:** $O(a) \subsetneq \{a\}$, including deletion $O(a) = \varnothing$.
- **Amplification:** $O(a) \supsetneq \{a\}$, including duplication (multiplicity increases without assuming numeric element values).
- **Substitution:** $O(a)$ replaces $a$ with a different multiset of symbols.
- **Mixed:** $O$ both consumes and produces, possibly changing labels as well as multiplicities.

---

## Axis 4: Context Dependence (Chapter 4)

Context asks what information the operator is allowed to read when a rule fires at $v$:

- **Context-free:** $O$ depends only on $\mu(v)$.
- **Boundary-sensitive:** $O$ depends on the attachment interface (ports/tentacles) of $v$.
- **Neighbour-sensitive:** $O$ depends on the multiset labels of vertices adjacent to $v$.
- **Global:** $O$ depends on the whole graph $G$.

Moving from context-free to neighbour-sensitive rules is the shift from context-free to context-sensitive graph rewriting, where confluence becomes subtle because neighbouring expansions can alter each other's guards.

---

## Axis 5: Timing (Chapter 4)

Two distinct kinds of sequencing must not be conflated:

- **Intra-rule staging:** A single expansion applies a pipeline of local operators $O = O_n \circ \cdots \circ O_1$.
  - *Invariant caveat:* If the stages are reduction-then-amplification, intermediate multisets may temporarily violate a conservation invariant even when the composite rule restores it.
- **Inter-rule scheduling:** Different nodes in $G$ expand in some order (sequential, parallel, or asynchronous), which governs confluence, termination, and order-dependence.

---

## Axis 6: Element Roles (Chapter 3)

Borrowed from reaction systems, each element in $M$ can play a distinct operational role—separating *existence requirements* from *preservation requirements*:

- **Prerequisite:** Must be present for the rule to fire.
- **Catalyst:** Must be present, and is not consumed.
- **Fuel:** Is consumed by the expansion.
- **Product:** Is created by the expansion.
- **Inhibitor:** Prevents the rule from firing when present.
- **Bystander:** Copied through unchanged.

---

## Compact Formal Signature (Chapter 4)

A general rule is a 6-tuple:

$$r = (M,\; P,\; O,\; H,\; \beta,\; \tau)$$

where $M$ is the required input multiset, $P$ is the selection predicate, $O$ is the local operator, $H$ is the inserted subgraph, $\beta$ is the boundary tentacle map, and $\tau$ is the intra-rule stage schedule. The label allocation condition is:

$$\sum_{w \in V(H)} \ell(w) = O_P(M)$$

with **conservative expansion** (Lemma 3.1) as the case $O_P(M) = M$ (of which $O_P = \mathrm{id}$ is the simplest instance, allowing label permutations or multiplicity-preserving reassignments when $O_P \neq \mathrm{id}$).

---

## Summary

An expansion is characterized by **which regime it obeys**, **how much of the multiset it touches**, **what arithmetic it performs**, **what context it reads**, **when each stage runs**, and **what role each element plays**. Because these six axes vary independently, a faceted taxonomy gives the book a stable vocabulary across Chapters 3–6.
