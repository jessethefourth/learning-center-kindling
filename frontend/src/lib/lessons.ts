/** Small helpers for multi-part lessons (pure functions, tested in tests/lessons.test.ts). */

export const MAX_PART = 50; // the backend refuses anything above this

/** Read ?part=N from the address: anything missing, odd or out of range becomes a safe 1..50. */
export function partFromSearch(raw: string | null): number {
  const n = Number.parseInt(raw ?? '1', 10);
  if (!Number.isFinite(n) || n < 1) return 1;
  return Math.min(MAX_PART, n);
}

/** The topic page address that opens a given lesson part (part 1 needs no ?part). */
export function partHref(topicId: string, part: number | null | undefined): string {
  const base = `/topics/${encodeURIComponent(topicId)}`;
  return part && part > 1 ? `${base}?part=${part}` : base;
}
