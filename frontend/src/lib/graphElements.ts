import type { ElementDefinition } from 'cytoscape';
import type { Bridge, Domain, ProgressMap, TopicSummary } from '../api/types';
import { stateOf } from './mastery';

/**
 * DATA COLORS, not theme colors: one per field, so fields can be told apart on the graph and in
 * lists. Color names come from kb/domains.yaml. Lighter shades so the dots read on the dark
 * background (each is >= 3:1 against --bg). Field names are always shown as text too, so color is
 * never the only clue. See docs/DESIGN.md, "Data colors".
 */
export const FIELD_COLORS: Record<string, string> = {
  slate: '#94a3b8',
  blue: '#60a5fa',
  gray: '#9ca3af',
  red: '#f87171',
  indigo: '#818cf8',
  violet: '#a78bfa',
  amber: '#fbbf24',
  green: '#4ade80',
  pink: '#f472b6',
  orange: '#fb923c',
  yellow: '#facc15',
  brown: '#c4925f',
  teal: '#2dd4bf',
  purple: '#c084fc',
};
export const FALLBACK_COLOR = '#9aa3ad';

export function fieldColor(domain: Domain | undefined): string {
  return (domain && FIELD_COLORS[domain.color]) ?? FALLBACK_COLOR;
}

/**
 * Turn KB data into Cytoscape "elements": one node per topic, a solid edge from each prerequisite
 * to the topic that needs it, and a dashed edge between topics joined by a bridge.
 * Only topics in `visibleFields` are included, and edges are dropped if either end is hidden.
 * Each node gets a `mastery-<state>` class so the graph can show progress (see TopicGraph).
 */
export function toGraphElements(
  topics: TopicSummary[],
  bridges: Bridge[],
  domains: Domain[],
  visibleFields: Set<string>,
  progress?: ProgressMap,
): ElementDefinition[] {
  const domainById = new Map(domains.map((d) => [d.id, d]));
  const shown = new Set(topics.filter((t) => visibleFields.has(t.field)).map((t) => t.id));

  const nodes: ElementDefinition[] = topics
    .filter((t) => shown.has(t.id))
    .map((t) => ({
      group: 'nodes',
      data: {
        id: t.id,
        label: t.title,
        field: t.field,
        color: fieldColor(domainById.get(t.field)),
        size: 14 + t.est_hours * 2,
      },
      classes: [`mastery-${stateOf(progress, t.id)}`, t.is_bridge ? 'bridge-topic' : '']
        .filter(Boolean)
        .join(' '),
    }));

  const prereqEdges: ElementDefinition[] = topics.flatMap((t) =>
    t.prereqs
      .filter((p) => shown.has(p) && shown.has(t.id))
      .map((p) => ({
        group: 'edges' as const,
        data: { id: `prereq:${p}->${t.id}`, source: p, target: t.id },
        classes: 'prereq',
      })),
  );

  const bridgeEdges: ElementDefinition[] = [];
  for (const b of bridges) {
    const ends = b.connects.filter((id) => shown.has(id));
    for (let i = 0; i < ends.length; i++) {
      for (let j = i + 1; j < ends.length; j++) {
        bridgeEdges.push({
          group: 'edges',
          data: {
            id: `${b.id}:${ends[i]}~${ends[j]}`,
            source: ends[i],
            target: ends[j],
            label: b.title,
          },
          classes: 'bridge',
        });
      }
    }
  }

  return [...nodes, ...prereqEdges, ...bridgeEdges];
}
