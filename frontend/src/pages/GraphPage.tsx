import { useMemo, useState } from 'react';
import { useNavigate } from 'react-router';
import { useBridges, useDomains, useTopics } from '../api/kb';
import { useProgress } from '../api/progress';
import MasteryLegend from '../components/MasteryLegend';
import TopicGraph, { type GraphLayout } from '../components/TopicGraph';
import { fieldColor, toGraphElements } from '../lib/graphElements';

export default function GraphPage() {
  const navigate = useNavigate();
  const domains = useDomains();
  const topics = useTopics();
  const bridges = useBridges();
  // Progress is optional for drawing: if it fails, the graph still shows (everything unknown).
  const progress = useProgress();
  const [hidden, setHidden] = useState<Set<string>>(new Set());
  const [layout, setLayout] = useState<GraphLayout>('cose');

  const visible = useMemo(
    () => new Set((domains.data ?? []).map((d) => d.id).filter((id) => !hidden.has(id))),
    [domains.data, hidden],
  );
  const elements = useMemo(
    () =>
      topics.data && bridges.data && domains.data
        ? toGraphElements(topics.data, bridges.data, domains.data, visible, progress.data)
        : [],
    [topics.data, bridges.data, domains.data, visible, progress.data],
  );

  if (domains.error || topics.error || bridges.error) {
    return (
      <p className="p-6 text-red-600">
        Couldn&apos;t load the knowledge base. Is `make api` running?
      </p>
    );
  }
  if (!domains.data || !topics.data || !bridges.data) {
    return <p className="p-6">Loading the map…</p>;
  }

  const toggle = (id: string) =>
    setHidden((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });

  const countByField = new Map<string, number>();
  for (const t of topics.data) countByField.set(t.field, (countByField.get(t.field) ?? 0) + 1);
  const shownCount = topics.data.filter((t) => visible.has(t.field)).length;

  return (
    <div className="flex h-[calc(100vh-5.5rem)] flex-col md:flex-row">
      <aside className="w-full shrink-0 overflow-y-auto border-b border-neutral-200 p-3 md:w-60 md:border-r md:border-b-0 dark:border-neutral-800">
        <h2 className="mb-2 text-sm font-semibold">Fields</h2>
        <div className="mb-2 flex gap-2 text-xs">
          <button className="underline" onClick={() => setHidden(new Set())}>
            All
          </button>
          <button
            className="underline"
            onClick={() => setHidden(new Set(domains.data.map((d) => d.id)))}
          >
            None
          </button>
        </div>
        <ul className="space-y-1">
          {domains.data.map((d) => (
            <li key={d.id}>
              <label className="flex cursor-pointer items-center gap-2 text-sm">
                <input type="checkbox" checked={!hidden.has(d.id)} onChange={() => toggle(d.id)} />
                <span
                  className="inline-block h-3 w-3 rounded-full"
                  style={{ backgroundColor: fieldColor(d) }}
                />
                <span className="flex-1">{d.title}</span>
                <span className="text-xs text-neutral-500">{countByField.get(d.id) ?? 0}</span>
              </label>
            </li>
          ))}
        </ul>
        <h2 className="mt-4 mb-1 text-sm font-semibold">Layout</h2>
        <select
          className="w-full rounded border border-neutral-300 bg-transparent p-1 text-sm dark:border-neutral-700"
          value={layout}
          onChange={(e) => setLayout(e.target.value as GraphLayout)}
        >
          <option value="cose">Map (clustered)</option>
          <option value="breadthfirst">Layers (prerequisites first)</option>
        </select>
        <h2 className="mt-4 mb-1 text-sm font-semibold">Key</h2>
        <ul className="space-y-1 text-xs text-neutral-600 dark:text-neutral-400">
          <li>→ grey arrow: prerequisite (learn first)</li>
          <li>
            <span className="text-yellow-500">- - -</span> yellow dashes: bridge between fields
          </li>
          <li>Yellow outline: topic is part of a bridge</li>
          <li>Bigger dot: more hours</li>
        </ul>
        <h2 className="mt-4 mb-1 text-sm font-semibold">Your progress</h2>
        <MasteryLegend />
        {progress.error && (
          <p className="mt-1 text-xs text-red-600">Couldn&apos;t load your progress.</p>
        )}
        <p className="mt-4 text-xs text-neutral-500">
          Showing {shownCount} of {topics.data.length} topics. Click a dot to open it.
        </p>
      </aside>
      <section className="min-h-[60vh] flex-1">
        <TopicGraph
          elements={elements}
          layout={layout}
          onSelect={(id) => navigate(`/topics/${encodeURIComponent(id)}`)}
        />
      </section>
    </div>
  );
}
