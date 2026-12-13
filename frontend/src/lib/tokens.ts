/**
 * Read a design token's current value, for code that can't use CSS classes (the graph draws on a
 * <canvas>, so Cytoscape needs actual colors). The values still live only in styles/tokens.css.
 */
export function cssVar(name: string, fallback = ''): string {
  if (typeof document === 'undefined') return fallback;
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim() || fallback;
}
