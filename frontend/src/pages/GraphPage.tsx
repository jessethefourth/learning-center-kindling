import { useMemo, useState } from 'react';
import { useNavigate } from 'react-router';
import { useBridges, useDomains, useTopics } from '../api/kb';
import { useProgress } from '../api/progress';
import MasteryLegend from '../components/MasteryLegend';
import TopicGraph, { type GraphLayout } from '../components/TopicGraph';
import { Button, Checkbox, Notice, Page, PageHeader, Select, Skeleton } from '../components/ui';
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
      <Page>
        <PageHeader title="Graph" />
        <Notice tone="danger">Couldn&apos;t load the knowledge base. Is `make api` running?</Notice>
      </Page>
    );
  }
  if (!domains.data || !topics.data || !bridges.data) {
    return (
      <div aria-busy="true" aria-label="Loading the map" className="flex gap-4 p-4 md:h-screen">
        <Skeleton className="hidden h-full w-60 md:block" />
        <Skeleton className="h-[60vh] flex-1 md:h-full" />
      </div>
    );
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

  const heading = 'text-section mt-6 mb-2 font-semibold';
  return (
    // Full height beside the sidebar on wide windows; stacked on narrow ones.
    <div className="flex flex-col md:h-screen md:flex-row">
      <aside className="border-border w-full shrink-0 overflow-y-auto border-b p-4 md:w-64 md:border-r md:border-b-0">
        <h1 className="sr-only">Graph</h1>
        <h2 className="text-section font-semibold">Fields</h2>
        <div className="mt-2 flex gap-2">
          <Button onClick={() => setHidden(new Set())}>All</Button>
          <Button onClick={() => setHidden(new Set(domains.data.map((d) => d.id)))}>None</Button>
        </div>
        <ul className="mt-2">
          {domains.data.map((d) => (
            <li key={d.id}>
              <Checkbox
                checked={!hidden.has(d.id)}
                onChange={() => toggle(d.id)}
                label={
                  <span className="flex items-center gap-2">
                    <span
                      aria-hidden
                      className="inline-block h-3 w-3 shrink-0 rounded-full"
                      style={{ backgroundColor: fieldColor(d) }}
                    />
                    <span className="text-secondary flex-1">{d.title}</span>
                    <span className="text-muted font-mono text-tag">
                      {countByField.get(d.id) ?? 0}
                    </span>
                  </span>
                }
              />
            </li>
          ))}
        </ul>
        <h2 className={heading}>Layout</h2>
        <Select
          className="w-full"
          aria-label="Layout"
          value={layout}
          onChange={(e) => setLayout(e.target.value as GraphLayout)}
        >
          <option value="cose">Map (clustered)</option>
          <option value="breadthfirst">Layers (prerequisites first)</option>
        </Select>
        <h2 className={heading}>Key</h2>
        <ul className="text-muted text-secondary space-y-1">
          <li>→ grey arrow: prerequisite (learn first)</li>
          <li>
            <span className="text-bridge">- - -</span> violet dashes: bridge between fields
          </li>
          <li>Violet outline: topic is part of a bridge</li>
          <li>Bigger dot: more hours</li>
        </ul>
        <h2 className={heading}>Your progress</h2>
        <MasteryLegend />
        {progress.error && (
          <Notice tone="danger" className="mt-1">
            Couldn&apos;t load your progress.
          </Notice>
        )}
        <p className="text-muted text-label mt-6">
          Showing <span className="font-mono">{shownCount}</span> of{' '}
          <span className="font-mono">{topics.data.length}</span> topics. Click a dot to open it.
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
