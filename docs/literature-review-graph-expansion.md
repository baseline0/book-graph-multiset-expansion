# Literature review · graph multiset expansion

## Scope and outcome

This review supports Chapters 3–4 and the structural appendix. The book combines
vertex-local multiset guards, replacement graphs, and explicit boundary routing.
Each ingredient has substantial precedent. The candidate contribution is the
precise interaction of these choices under a specified residual-anchor policy.
No priority or general novelty claim follows from this review.

## Evidence and search limits

The local `tool-lit-review` metadata export returned two membrane-computing
papers. `tool-rag` reported 83 chunks across those two papers in the restricted
index. Search for multiset evolution rules returned relevant passages, including
nondeterministic and maximally parallel application. The 2025 paper is CC BY 4.0
with PDF SHA-256 `533c83ec882ee84a8d4c0d048694f3f5f4820d1999cb79fbf2d6f20a1278bd2d`.
The 2010 paper has an arXiv nonexclusive distribution licence and is used for
bibliographic context only. Retrieved text was not copied into this review.

The default RAG index had no graph-grammar corpus. The literature tool's
`rag_search` failed with a missing relative `tool-rag` path. Direct
`tool-rag` search on the explicit restricted index worked. No graph-specific
RAG index was built in this pass. Graph sources below were checked against
publisher pages, author-hosted material or abstracts as indicated. This is a
bounded review, not an exhaustive novelty search.

## Historical foundations

| Source | What it supports | Boundary for this book |
|---|---|---|
| [Rozenberg, ed., Handbook of Graph Grammars and Computing by Graph Transformation, vol. 1 (1997)](https://books.google.com/books?id=P3r82gfRf8MC) | Historical taxonomy of graph grammars, including replacement and embedding approaches. Bibliographic overview. | Compare node replacement and hyperedge replacement explicitly. The book expands vertices and routes incidences through ports, so call it HRG-inspired rather than asserting equivalence to standard HRG. |
| [Courcelle, The monadic second-order logic of graphs I (1990)](https://doi.org/10.1016/0890-5401(90)90043-H) · [author copy](https://www.labri.fr/perso/courcell/Textes1/MSOL01%281990%29.pdf) | MSO definability implies recognizability in the specified graph algebra. The author abstract describes directed hyperedge-labelled graphs with distinguished vertices. | State the algebra, signature and logical vocabulary. Recognizability depends on the operations. Do not infer that arbitrary multiset-guarded rewrite reachability is MSO-definable. |
| [Courcelle, The monadic second-order logic of graphs V (1991)](https://www.sciencedirect.com/science/article/pii/030439759190387H) | The converse is established for an appropriate context-free setting with MSO-definable derivation trees. Publisher abstract. | Do not claim an unconditional equivalence between definability and recognizability. |
| [Ehrig et al., Fundamentals of Algebraic Graph Transformation (2006)](https://doi.org/10.1007/3-540-31188-2) | Standard reference for typed graphs, DPO rules, matches and gluing. Publisher bibliographic record; use as attribution. | A DPO interface preserves specified context. The book's residual-anchor policy needs a translation and hypotheses before invoking DPO theorems. |
| [Ehrig and Rosen, Parallelism and concurrency of graph manipulations (1980)](https://www.sciencedirect.com/science/article/pii/030439758090016X) | Sequential independence permits a parallelism result. More general dependent sequences can be represented by concurrent productions under the paper's conditions. Publisher abstract. | The book's disjoint guard counts do not establish structural independence. Compare the actual matches and residual routing before claiming a diamond. |
| [Păun, Computing with Membranes (2000)](https://doi.org/10.1006/jcss.1999.1693) · [author survey](https://www.cs.auckland.ac.nz/~cristian/toprint/membrane_comput.pdf) | Multiset evolution, catalysts and membrane-local rules provide a historical resource-rewriting analogy. The retrieved 2010/2025 papers describe variants with maximal parallelism. | Sequential graph replacement and boundary routing are additional semantics. Conservation is a rule condition here, not a universal property of P systems. |
| [Pshenitsyn, First-Order Intuitionistic Linear Logic and Hypergraph Languages (2025)](https://doi.org/10.4230/LIPIcs.ICALP.2025.170) | Sections 2.1 and 2.2 introduce hypergraph transformation and linear logic; the paper uses external nodes for gluing and labels on hyperedges. Open HTML, CC BY 4.0 per the book's pinned record. | Contextual connection for CH4-E01/E03. Its hyperedge-labelled formalism and logic results differ from our vertex multisets. No equivalence or novel theorem is inferred. |
| [Andersen et al., Inferring chemical reaction patterns using rule composition in graph grammars (2013)](https://doi.org/10.1186/1759-2208-4-4) | The DPO and concurrency section gives a concrete rule-composition application with atom preservation. | A useful comparison for conserved labels and composition. Chemical atom mapping and our freely allocated vertices differ. |

## What to refine in the book

1. **Separate three invariants.** CH4-E02 is pointwise multiset accounting under
   exact partition and residual allocation. Endpoint validity needs fresh
   vertices and total compatible port maps. Undirected connectivity needs a
   separate sufficient condition such as connected insertion and a connected
   host. None of these alone establishes directed reachability.
2. **Name the comparison relation.** For same-target rewrites, specify how the
   second match follows the residual anchor and which vertex identities are
   identified. The current same-target counterexample shows why guard
   compatibility alone is insufficient. The anchor-coherent result fixes
   routing and fresh allocations and compares port-labelled edge multisets.
   Its Lean model and bounded Python cases have different proof scopes.
3. **State the novelty question narrowly.** Does allowing non-anchor routing
   admit a weaker, checkable composition condition than anchor coherence?
   Search for a commuting square with an explicit residual match. Compare
   against DPO independence and graph-grammar embedding results before claiming
   originality. A counterexample to a proposed condition is a useful result.
4. **Avoid conflating width and reachability.** A bounded interface on each
   production does not alone prove a uniform treewidth bound for every generated
   graph. Specify the grammar algebra and a derivation/decomposition argument.

## Small next experiment

Freeze the current anchor-coherent theorem as the positive control and the
same-target example as the negative control. Enumerate two productions with
small port sets, bounded multiplicities and one non-anchor attachment. Compare
both orders using a declared residual-match policy and labelled multigraph
isomorphism. Record rejected applications separately from unequal results.
Minimize any witness and replay it in Python. Only propose a new Lean lemma
after a condition survives these tests and a hand proof. Bounded search can
refute a general claim and cannot prove it.

## Follow-up retrieval

Add a graph-specific, licence-aware source manifest before indexing. Prioritize
Courcelle's HR algebra/recognizability work, DPO independence and concurrency,
and node-replacement embedding. Use licensed open sources for full-text
indexing and attribution-only records for closed monographs. Keep the current
bibliographic export workflow authoritative; do not hand-edit generated BibTeX.
