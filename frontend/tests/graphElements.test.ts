import { describe, expect, it } from 'vitest';
import type { Bridge, Domain, TopicSummary } from '../src/api/types';
import { FALLBACK_COLOR, fieldColor, toGraphElements } from '../src/lib/graphElements';

const domains: Domain[] = [
  { id: 'net', title: 'Networking', color: 'blue' },
  { id: 'elec', title: 'Electrical', color: 'amber' },
  { id: 'math', title: 'Math', color: 'teal' },
];
const topic = (
  id: string,
  field: string,
  prereqs: string[] = [],
  is_bridge = false,
): TopicSummary => ({
  id,
  title: id,
  field,
  difficulty: 1,
  est_hours: 2,
  prereqs,
  is_bridge,
});
const topics: TopicSummary[] = [
  topic('net.osi', 'net', [], true),
  topic('net.subnetting', 'net', ['net.osi'], true),
  topic('elec.ohms', 'elec', [], true),
  topic('math.boolean', 'math', [], true),
];
const bridges: Bridge[] = [
  {
    id: 'bridge.binary',
    title: 'Binary',
    connects: ['math.boolean', 'net.subnetting', 'elec.ohms'],
    why: 'x',
    topic: null,
  },
];
const all = new Set(domains.map((d) => d.id));

const nodes = (els: ReturnType<typeof toGraphElements>) => els.filter((e) => e.group === 'nodes');
const edges = (els: ReturnType<typeof toGraphElements>) => els.filter((e) => e.group === 'edges');

describe('toGraphElements', () => {
  it('makes one node per topic', () => {
    const els = toGraphElements(topics, bridges, domains, all);
    expect(nodes(els).map((n) => n.data.id)).toEqual(topics.map((t) => t.id));
  });

  it('draws prerequisite edges from the prerequisite to the topic', () => {
    const els = toGraphElements(topics, [], domains, all);
    expect(edges(els)).toEqual([
      expect.objectContaining({
        data: expect.objectContaining({ source: 'net.osi', target: 'net.subnetting' }),
      }),
    ]);
  });

  it('joins every pair of topics in a bridge with a dashed bridge edge', () => {
    const bridgeEdges = edges(toGraphElements(topics, bridges, domains, all)).filter(
      (e) => e.classes === 'bridge',
    );
    expect(bridgeEdges).toHaveLength(3); // 3 topics -> 3 pairs
  });

  it('colors nodes by field and marks bridge topics', () => {
    const osi = nodes(toGraphElements(topics, bridges, domains, all))[0];
    expect(osi.data.color).toBe('#60a5fa'); // blue, the dark-theme shade
    expect(osi.classes).toContain('bridge-topic');
  });

  it('hides fields and drops edges that would point at hidden topics', () => {
    const els = toGraphElements(topics, bridges, domains, new Set(['net', 'math']));
    expect(nodes(els).map((n) => n.data.id)).not.toContain('elec.ohms');
    for (const e of edges(els)) {
      expect(e.data.source).not.toBe('elec.ohms');
      expect(e.data.target).not.toBe('elec.ohms');
    }
    expect(edges(els).filter((e) => e.classes === 'bridge')).toHaveLength(1);
  });
});

describe('fieldColor', () => {
  it('falls back for an unknown color name', () => {
    expect(fieldColor({ id: 'x', title: 'X', color: 'plaid' })).toBe(FALLBACK_COLOR);
    expect(fieldColor(undefined)).toBe(FALLBACK_COLOR);
  });
});

describe('mastery on the graph', () => {
  it('gives each node a mastery class, unknown by default', () => {
    const progress = {
      'net.osi': { state: 'learning', confidence: 0.2, source: 'placement', updated_at: null },
    } as const;
    const els = toGraphElements(topics, bridges, domains, all, progress);
    const byId = new Map(nodes(els).map((n) => [n.data.id, n.classes]));
    expect(byId.get('net.osi')).toContain('mastery-learning');
    expect(byId.get('net.subnetting')).toContain('mastery-unknown');
    expect(byId.get('net.osi')).toContain('bridge-topic');
  });
});
