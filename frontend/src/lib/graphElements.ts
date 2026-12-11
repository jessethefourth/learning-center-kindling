import type { ElementDefinition } from 'cytoscape';
import type { Bridge, Domain, ProgressMap, TopicSummary } from '../api/types';
import { stateOf } from './mastery';

/** Color names from kb/domains.yaml mapped to concrete colors that read on light and dark. */
export const FIELD_COLORS: Record<string, string> = {
  slate: '#64748b',
  blue: '#2563eb',
  gray: '#6b7280',
  red: '#dc2626',
  indigo: '#4f46e5',
  violet: '#7c3aed',
  amber: '#d97706',
  green: '#16a34a',
  pink: '#db2777',
  orange: '#ea580c',
  yellow: '#ca8a04',
  brown: '#92400e',
  teal: '#0d9488',
  purple: '#9333ea',
};
export const FALLBACK_COLOR = '#737373';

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
