# Appendix B. A small structural core

This appendix sketches the definitions needed to compare the book's model
with graph grammars and algebraic graph transformation. It is a guide to
future formalization. The present Lean development proves the label
conservation statements in `BookProofs.Conservation`; it does not formalize
the general results below.

## Graphs and maps

Use finite directed multigraphs when parallel edges matter. A graph has
vertex and edge sets \(V,E\) and maps \(s,t:E\to V\). A morphism has
component maps \(f_V,f_E\) satisfying
\(f_V\circ s=s'\circ f_E\) and \(f_V\circ t=t'\circ f_E\).
Labels, when present, must be preserved under the chosen label convention.
An isomorphism has bijective components and a structure-preserving inverse.
In the category of directed multigraphs, a morphism is monic precisely when
both components are injective.

A typed graph carries a morphism \(G\to T\) to a fixed type graph. A
morphism between typed graphs must commute with the two maps to \(T\).
This allows a rule to distinguish, for example, a port edge from a data edge.

## Replacement and width

A source-labelled graph has designated attachment vertices. Disjoint union
combines disjoint copies. Renaming changes source labels, and forgetting
removes a designation. Gluing identifies compatible sources. The precise
signature and source conventions matter when comparing two HR algebras.

Bounded-source hyperedge replacement is associated with bounded treewidth
under the appropriate graph representation. Clique-width uses a different
algebra of labelled vertices and edge operations. Do not identify these
width measures. The book's multiset guards add a separate constraint on
when a rule may fire.

## Recognition and logic

For a fixed algebraic signature, a language is recognizable when a
homomorphism into a finite algebra recognizes it. Equivalently, it is a
union of classes of a finite-index congruence compatible with the operations.
For many-sorted algebras, state the sorts and finiteness convention first.
A graph language is interpreted up to the isomorphism appropriate to its
signature.

MSO1 quantifies over vertices and sets of vertices. MSO2 also permits
edge and edge-set quantification in the usual incidence representation.
Courcelle's theorem relates fixed MSO2 properties to efficient model
checking on bounded-treewidth graphs, with the width and formula fixed.
The theorem is a literature reference here. A finite evaluator for a
small formula fragment would check examples without proving the theorem.

## Double pushout rewriting

A rule is a span \(L\leftarrow K\rightarrow R\). The interface \(K\)
describes the preserved part. Given a match \(m:L\to G\), a pushout
complement \(D\), when it exists, fits into the left square. The right
pushout then constructs \(H\).

\[
\begin{array}{ccccc}
L &\leftarrow& K &\rightarrow& R\\
\downarrow && \downarrow && \downarrow\\
G &\leftarrow& D &\rightarrow& H
\end{array}
\]

For injective rule legs and an injective match of ordinary finite graphs,
the dangling condition prevents deleting a vertex incident to an edge that
would remain. With more general matches, the identification condition also
constrains which elements may be identified. State the category and
injectivity assumptions before using either criterion.

For example, a rule that deletes a vertex and its incident edge can match a
two-vertex, one-edge graph. If the host has another edge incident to that
vertex outside the match, deletion fails the dangling condition. The
book's vertex expansion uses its own guard and attachment map. A DPO
comparison must establish the correspondence explicitly.

## Proposed checks and stopping point

- Start with finite fixtures for injective maps, type preservation and the
  dangling condition. Include a counterexample for each failed condition.
- Check a small gluing example by constructing the quotient and checking
  its universal property over the chosen finite test domain. Bounded
  enumeration supplies test evidence for that domain.
- Introduce a Lean definition or lemma only when a book claim needs it.
  Record `pending_lean` for other links. Check statement correspondence
  independently of kernel acceptance.
- Consider a finite MSO evaluator only when a chapter uses a specific
  predicate. Keep its syntax, domain and semantics explicit. Defer general
  automaton compilation and adhesive-HLR concurrency results.

Courcelle and Ehrig provide the scholarly background. The
[source manifest](../trace/literature-seeds.json) records reuse status.
The open Pshenitsyn examples are contextual definitions, with locators in
the [formula records](../trace/literature.jsonl).

## A note on the current Lean representation

The book's finite alphabet makes every multiplicity function finitely
supported. The Lean definition uses α → ℕ as a function space for arbitrary
α, without a finite-support constraint. Its conservation theorem holds in
that larger setting. A formal finite-support model would require an
additional hypothesis or a different representation.
