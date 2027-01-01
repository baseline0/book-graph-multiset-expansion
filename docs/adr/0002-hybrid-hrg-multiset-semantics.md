# ADR-0002: Hybrid HRG Tentacles and Multiset-Guarded Rewriting

- **Status:** Accepted
- **Date:** 2027-01-01

## Context
Pure Node-Label Controlled (NLC) grammars make multi-vertex subgraph insertion awkward, while pure Hyperedge-Replacement Grammars (HRG) lack content-driven multiset rule selection.

## Decision
Standardize Chapter 4 and downstream chapters on a **hybrid multiset-guarded HRG model** $G = (V, E, \mu, \partial)$ with productions $p = (M_{\text{guard}}, H, \beta)$:
- **Rule guard (NLC-style):** $p$ is eligible at vertex $v$ iff $M_{\text{guard}} \subseteq \mu(v)$.
- **Attachment (HRG-style):** External edges on boundary ports $P$ reconnect to vertices of $H$ via $\beta : P \to V_H$.
- **Flagship application (Chapter 6):** Compiler / workflow DAG lowering, with molecular retrosynthesis as secondary example and supply-chain BOM expansion as an exercise.
