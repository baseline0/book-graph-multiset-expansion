# Residual routing · literature comparison and bounded search

## Retrieval receipt

The [fetch manifest](../trace/graph-literature-fetch-manifest.json) pins the
exact PDF bytes and CC BY 4.0 licences. A local `tool-lit-review rag-ingest`
run verified both digests and built a paper-specific index with
`nomic-embed-text:latest`. The index manifest reports 57 chunks for
Pshenitsyn and 72 for Campbell and Plump. The local index and run receipt
live in the ignored `working/` directory. The initial attempt failed because
`tool-rag` was absent from PATH. Retrying with the installed executable
succeeded. Direct `tool-rag` searches returned both expected sources for
their respective queries.

The tag is a floating model alias. Immediately after the run, the local
Ollama tags endpoint reported digest
`0a109f422b47e3a30ba2b10eca18548e944e8a23073ee3f3e947efcf3c45e59f`
for that tag. The receipt itself does not pin the digest, so this observation
does not establish byte-reproducible embeddings.
Retrieval supports navigation to sources; it does not verify a mathematical
claim. Closed Courcelle and Ehrig monographs remain attribution-only.

## Comparison

- [Campbell and Plump (2021)](https://doi.org/10.1016/j.tcs.2021.06.010)
  distinguish parallel independence, strong joinability and confluence on a
  selected graph class. Theorem 2.6 gives commutativity for parallel
  independent transformations. Their generalized critical-pair analysis
  requires its own hypotheses. Our same-target residual-anchor policy is
  not automatically a DPO match or an instance of that theorem.
- [Pshenitsyn (2025)](https://doi.org/10.4230/LIPIcs.ICALP.2025.170)
  defines hyperedge replacement by gluing external nodes in Definition 7.
  Definition 8 extends the presentation to subhypergraph transformations.
  The book instead consumes a vertex-local multiset guard and redirects
  incidences. A translation preserving matches and residuals remains to be
  established.
- [Andersen et al. (2013)](https://doi.org/10.1186/1759-2208-4-4)
  provide a close application precedent for composing DPO rules with atom
  conservation. Their CC BY 2.0 article is referenced here as context and
  was not included in the index because the ingest contract does not support
  that licence identifier.

## Bounded result

`tests/unit/test_bounded_routing_search.py` runs both orders with two
conservative rules, one inserted edge per rule, two ports, all 16 pairs of
attachment maps, and 153 host edge multisets of size at most two. Both rules
follow the designated residual anchor. The comparison identifies the final
anchors and retains all other allocation IDs and edge orientations.

Of 2,448 comparisons, 1,934 differed under that fixed-ID comparison. Three
of 16 routing-map pairs agreed on all 153 hosts. In each of these pairs both
maps route the inserted anchor's incident port `r` to the anchor, and at
least one map routes both ports to the anchor. The other map may route `l`
to the non-anchor vertex.

Fixed-ID inequality can be stronger than failure of graph isomorphism.
These counts do not establish non-isomorphism for every differing case.
The separate same-target regression gives a degree-based non-isomorphism
witness. This search is finite evidence for a candidate sufficient
condition, with the inserted graph and port pattern fixed as above.

## Next proof obligation

For arbitrary inserted graphs, require each rule to route every port
incident to the other rule's anchor back to its own anchor. For each
original host port, require at least one of the two maps to route it to
the anchor. Investigate whether these conditions suffice when port names
are retained and fresh allocations are fixed across orders. Prove the
claim by splitting edges into host incidences, inserted anchor incidences,
and untouched edges. Check self-loops and shared ports explicitly.

This is a candidate condition. The current experiment does not prove it.
A useful next step is to vary inserted edge patterns and attempt a hand
proof before extending the Lean statement. General confluence, termination,
and directed reachability remain separate obligations.
