/**
 * Pure conservation-ledger kernel (no DOM dependencies).
 */

/**
 * Drop zero/non-positive entries and return a sorted plain object.
 * @param {Record<string, number>} ms
 * @returns {Record<string, number>}
 */
export function normalizeMultiset(ms) {
  const out = {};
  for (const key of Object.keys(ms || {}).sort()) {
    const val = Number(ms[key] || 0);
    if (val > 0) out[key] = val;
  }
  return out;
}

/**
 * Sum vertex multiset allocations across inserted subgraph H.
 * @param {Record<string, Record<string, number>>} allocations
 * @returns {Record<string, number>}
 */
export function sumAllocations(allocations) {
  const total = {};
  for (const vertexId of Object.keys(allocations || {})) {
    const ms = allocations[vertexId] || {};
    for (const [sym, cnt] of Object.entries(ms)) {
      if (cnt > 0) total[sym] = (total[sym] || 0) + cnt;
    }
  }
  return normalizeMultiset(total);
}

/**
 * Pointwise multiset inclusion: a <= b iff for all k, a[k] <= b[k].
 * @param {Record<string, number>} a
 * @param {Record<string, number>} b
 * @returns {boolean}
 */
export function isSubmultiset(a, b) {
  for (const [sym, cnt] of Object.entries(a)) {
    if (cnt > (b[sym] || 0)) return false;
  }
  return true;
}

/**
 * Classify conservation regime by pointwise multiset inclusion.
 * @param {Record<string, number>} before
 * @param {Record<string, number>} after
 * @returns {"conservative" | "contractive" | "expansive" | "mixed"}
 */
export function classifyRegime(before, after) {
  const b = normalizeMultiset(before);
  const a = normalizeMultiset(after);
  const aLeB = isSubmultiset(a, b);
  const bLeA = isSubmultiset(b, a);
  if (aLeB && bLeA) return "conservative";
  if (aLeB) return "contractive";
  if (bLeA) return "expansive";
  return "mixed";
}

/**
 * Compute per-symbol diff rows between before (M) and after (sum l(w)).
 * @param {Record<string, number>} before
 * @param {Record<string, number>} after
 */
export function computeDiff(before, after) {
  const b = normalizeMultiset(before);
  const a = normalizeMultiset(after);
  const keys = Array.from(new Set([...Object.keys(b), ...Object.keys(a)])).sort();
  return keys.map((symbol) => {
    const bCount = b[symbol] || 0;
    const aCount = a[symbol] || 0;
    const delta = aCount - bCount;
    const status = delta === 0 ? "preserved" : delta < 0 ? "consumed" : "produced";
    return { symbol, before: bCount, after: aCount, delta, status };
  });
}
