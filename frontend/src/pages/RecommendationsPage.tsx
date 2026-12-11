import { Link } from 'react-router';
import { useDomains } from '../api/kb';
import { useRecommendations } from '../api/recommend';
import { MasteryDot } from '../components/MasteryLegend';
import LessonBadge from '../components/LessonBadge';
import WeightSliders, { FACTOR_COLORS } from '../components/WeightSliders';
import { FACTOR_INFO, FACTOR_ORDER } from '../lib/factors';
import { fieldColor } from '../lib/graphElements';

export default function RecommendationsPage() {
  const recs = useRecommendations(20);
  const domains = useDomains();
  const domainOf = (id: string) => domains.data?.find((d) => d.id === id);

  if (recs.error) return <p className="p-6 text-red-600">Couldn&apos;t load recommendations.</p>;
  if (!recs.data) return <p className="p-6">Scoring…</p>;
  const { items, almost, weights } = recs.data;

  return (
    <div className="mx-auto grid max-w-6xl gap-6 p-6 md:grid-cols-[1fr_18rem]">
      <article>
        <h1 className="text-2xl font-bold">What to learn next</h1>
        <p className="mt-1 text-sm text-neutral-500">
          Only topics whose prerequisites you&apos;ve finished. Bars show what each score is made
          of.
        </p>
        <ol className="mt-4 space-y-3">
          {items.map((r, i) => (
            <li
              key={r.topic_id}
              className="rounded border border-neutral-200 p-3 dark:border-neutral-800"
            >
              <div className="flex items-start gap-3">
                <span className="w-6 text-right text-sm text-neutral-500 tabular-nums">
                  {i + 1}
                </span>
                <div className="flex-1">
                  <div className="flex flex-wrap items-center gap-2">
                    <MasteryDot state={r.state} color={fieldColor(domainOf(r.field))} />
                    <Link
                      className="font-medium underline"
                      to={`/topics/${encodeURIComponent(r.topic_id)}`}
                    >
                      {r.title}
                    </Link>
                    <span className="text-xs text-neutral-500">
                      {domainOf(r.field)?.title ?? r.field}
                    </span>
                    <LessonBadge ready={r.has_lesson} />
                    <span className="ml-auto text-sm tabular-nums">{r.score.toFixed(2)}</span>
                  </div>
                  <p className="mt-1 text-sm">{r.why}</p>
                  {/* One bar, split into each factor's weighted contribution. */}
                  <div
                    className="mt-2 flex h-2 overflow-hidden rounded bg-neutral-200 dark:bg-neutral-800"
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
              </div>
            </li>
          ))}
        </ol>
        {items.length === 0 && <p className="mt-4 text-sm">Nothing ready right now.</p>}

        <h2 className="mt-8 text-lg font-semibold">Almost unlocked</h2>
        <p className="text-sm text-neutral-500">One prerequisite away.</p>
        <ul className="mt-2 space-y-1 text-sm">
          {almost.map((a) => (
            <li key={a.topic_id}>
              <Link className="underline" to={`/topics/${encodeURIComponent(a.topic_id)}`}>
                {a.title}
              </Link>{' '}
              <span className="text-neutral-500">after</span>{' '}
              <Link className="underline" to={`/topics/${encodeURIComponent(a.missing_id)}`}>
                {a.missing_title}
              </Link>
            </li>
          ))}
        </ul>
      </article>
      <aside>
        <WeightSliders saved={weights} />
      </aside>
    </div>
  );
}
