# Multiset-Labelled Graph Expansion

*Mark Alexiuk (2027)*

> **Work in Progress:** This manuscript is an active early draft. See [outline.yaml](outline.yaml) for which sections have verified Lean 4 proofs and Python companion tests.

This book develops a **multiset-valued, attributed node- and hyperedge-replacement graph grammar**: starting from a single root node carrying a multiset $M$, rewriting rules consume sub-multisets of $M$ and insert structured subgraphs whose vertices inherit elements of $M$.

## Table of Contents

1. [Introduction: From Graph Collapse to Multiset Expansion](01-introduction.md)
2. [Contraction, Splitting, and Minors](02-contraction-and-expansion.md)
3. [Multisets as Node State and Rewrite Triggers](03-multisets-and-labels.md)
4. [Node- and Hyperedge-Replacement Graph Grammars](04-graph-grammars.md)
5. [Forbidden Induced Subgraphs and Graph Languages](05-forbidden-subgraphs.md)
6. [Applications: Chemistry, Compilers, Robotics, Biology, and Supply Chains](06-applications.md)

## Appendices

- [Reading and checking this book](appendix-a-reading-and-verification.md)
- [A small structural core](appendix-b-structural-core.md)
