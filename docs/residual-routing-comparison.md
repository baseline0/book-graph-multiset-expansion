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

## Canonical comparison

The same 2,448 cases were rerun with exhaustive permutations of fresh
non-anchor vertices. Vertex labels, port names, edge multiplicities,
the original host vertex `w`, and the identified residual anchor are
preserved. For directed comparison, endpoint order is preserved. For
undirected comparison, endpoint/port pairs are sorted.

| Comparison | Unequal cases | Routing pairs equal on every host |
|---|---:|---:|
| Fixed IDs, directed | 1,934 | 3/16 |
| Canonical IDs, directed | 1,420 | 6/16 |
| Canonical IDs, undirected | 1,420 | 6/16 |

Thus 514 fixed-ID disagreements disappear under the permitted renaming.
The remaining 1,420 are non-isomorphic under the specified comparison
relation for these finite fixtures. The six all-host pairs include the
three satisfying the sufficient condition below and three additional
pairs in this particular symmetric fixture. Those additional pairs do
not establish a general rule for arbitrary inserted graphs.

## Hand proof · sufficient condition with port coverage

Let productions p and q fire at the same vertex with label M. Their
guards g_p and g_q have joint budget g_p + g_q ≤ M. Each inserts a
finite graph with a designated anchor, and the second step follows the
first anchor. Fix disjoint fresh allocations for non-anchor vertices
across both orders. Port names are retained on rerouting. Write beta_p
and beta_q for the attachment maps and a_p and a_q for the initial
anchor labels. Require all of the following.

1. Each map is defined on the original host incidences and on the
   incidences at the other production's anchor.
2. For every port on p's anchor, beta_q sends that port to q's anchor.
   Symmetrically, beta_p sends every port on q's anchor to p's anchor.
3. For each original host port, at least one map sends the port to its
   own anchor.

Identify the final anchors in the two results and keep all other fresh
vertices fixed. Both orders are enabled because the joint guard budget
remains sufficient after the first subtraction and nonnegative anchor
allocation. The final anchor label in either order is
M − g_p − g_q + a_p + a_q. All other labels agree.

Consider each endpoint of each original edge separately. If both maps
send its port to their anchors, the endpoint finishes at the final
anchor in either order. If only p sends it to its anchor, the endpoint
finishes at q's non-anchor destination in either order. If only q sends
it to its anchor, the symmetric argument applies. The case where
neither sends it to an anchor is excluded by condition 3. An endpoint
outside the target is unchanged.

Now consider the edges inserted by p. Endpoints away from p's anchor
remain at their fixed fresh vertices in both orders. Endpoints at
p's anchor are redirected to q's anchor if p fires first, by condition
2, and are inserted at the identified final anchor if p fires second.
The argument for q's edges is symmetric. Applying this endpoint argument
twice covers loops, and treating each edge occurrence separately covers
parallel edges. The results agree under the stated identification.

This is a hand argument for two steps under the specified policy and
comparison. It does not prove unrestricted confluence, termination,
directed reachability or equivalence with DPO rewriting. The bounded
experiment checks the concrete implementation only on the listed
fixtures. A small Lean endpoint lemma may be worthwhile after review
of the port and allocation assumptions; a general confluence theorem
is outside this result's scope.
