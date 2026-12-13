import { Link } from 'react-router';
import { useDomains } from '../api/kb';
import { useRecommendations } from '../api/recommend';
import LessonBadge from '../components/LessonBadge';
import { MasteryDot } from '../components/MasteryLegend';
import WeightSliders from '../components/WeightSliders';
import {
  Card,
  EmptyState,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  SectionTitle,
} from '../components/ui';
import { FACTOR_COLORS, FACTOR_INFO, FACTOR_ORDER } from '../lib/factors';
import { fieldColor } from '../lib/graphElements';
import { queueNumber } from '../lib/today';

export default function RecommendationsPage() {
  const recs = useRecommendations(20);
  const domains = useDomains();
  const domainOf = (id: string) => domains.data?.find((d) => d.id === id);

  const header = (
    <PageHeader
      title="What to learn next"
      description="Only topics whose prerequisites you’ve finished. Bars show what each score is made of."
    />
  );
  if (recs.error)
    return (
      <Page width="wide">
        {header}
        <Notice tone="danger">Couldn&apos;t load recommendations.</Notice>
      </Page>
    );
  if (!recs.data)
    return (
      <Page width="wide">
        {header}
        <PageSkeleton />
      </Page>
    );
  const { items, almost, weights } = recs.data;

  return (
    <Page width="wide">
      {header}
      <div className="grid gap-6 md:grid-cols-[minmax(0,1fr)_18rem]">
        <div className="min-w-0">
          {items.length === 0 ? (
            <EmptyState title="Nothing ready right now." />
          ) : (
            <Card pad={false}>
              <ol>
                {items.map((r, i) => (
                  <li
                    key={r.topic_id}
                    className="border-border flex gap-4 border-b px-4 py-3 last:border-b-0"
                  >
                    <span className="text-accent w-8 flex-none font-mono">{queueNumber(i)}</span>
                    <div className="min-w-0 flex-1">
                      <div className="flex flex-wrap items-center gap-x-3 gap-y-1">
                        <MasteryDot state={r.state} color={fieldColor(domainOf(r.field))} />
                        <Link
                          className="text-text hover:text-accent-text font-semibold no-underline"
                          to={`/topics/${encodeURIComponent(r.topic_id)}`}
                        >
                          {r.title}
                        </Link>
                        <span className="text-muted text-secondary">
                          {domainOf(r.field)?.title ?? r.field}
                        </span>
                        <LessonBadge ready={r.has_lesson} />
                        <span className="ml-auto font-mono">{r.score.toFixed(2)}</span>
                      </div>
                      <p className="text-muted text-secondary mt-1">{r.why}</p>
                      {/* One bar, split into each factor's weighted contribution. */}
                      <div
                        className="bg-border mt-2 flex h-2 overflow-hidden rounded-full"
                        role="img"
                        aria-label={FACTOR_ORDER.map(
                          (f) => `${FACTOR_INFO[f].label} ${r.factors[f].contribution.toFixed(2)}`,
                        ).join(', ')}
                      >
                        {FACTOR_ORDER.map((f) => (
                          <span
                            key={f}
                            title={`${FACTOR_INFO[f].label}: ${r.factors[f].value.toFixed(2)} × ${r.factors[f].weight.toFixed(2)}`}
                            style={{
                              width: `${(r.factors[f].contribution / Math.max(r.score, 1)) * 100}%`,
                              backgroundColor: FACTOR_COLORS[f],
                            }}
                          />
                        ))}
                      </div>
                    </div>
                  </li>
                ))}
              </ol>
            </Card>
          )}

          <section className="mt-8">
            <SectionTitle>Almost unlocked</SectionTitle>
            <p className="text-muted text-secondary -mt-2 mb-3">One prerequisite away.</p>
            <ul className="text-secondary space-y-2">
              {almost.map((a) => (
                <li key={a.topic_id}>
                  <Link to={`/topics/${encodeURIComponent(a.topic_id)}`}>{a.title}</Link>{' '}
                  <span className="text-muted">after</span>{' '}
                  <Link to={`/topics/${encodeURIComponent(a.missing_id)}`}>{a.missing_title}</Link>
                </li>
              ))}
            </ul>
          </section>
        </div>
        <aside>
          <WeightSliders saved={weights} />
        </aside>
      </div>
    </Page>
  );
}
