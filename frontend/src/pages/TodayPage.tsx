import { useState } from 'react';
import { Link } from 'react-router';
import { useDomains } from '../api/kb';
import { useToday } from '../api/recommend';
import type { TodayItem } from '../api/types';
import { BUDGETS, minutesByKind } from '../lib/factors';
import { fieldColor } from '../lib/graphElements';
import LessonBadge from '../components/LessonBadge';

const KIND_LABEL: Record<TodayItem['kind'], string> = {
  review: 'Review',
  continue: 'Continue',
  bridge: 'Wildcard bridge',
  news: 'News',
  apply: 'Apply it',
  next: 'Next up',
};

function loadBudget(): number {
  try {
    const saved = Number(localStorage.getItem('kindling.budget'));
    return BUDGETS.some((b) => b.minutes === saved) ? saved : 30;
  } catch {
    return 30; // storage blocked: fall back to the default
  }
}

export default function TodayPage() {
  const [minutes, setMinutes] = useState(loadBudget);
  const plan = useToday(minutes);
  const domains = useDomains();
  const fieldOf = (topicId: string | null) =>
    domains.data?.find((d) => topicId?.startsWith(`${d.id}.`));

  const choose = (m: number) => {
    setMinutes(m);
    try {
      localStorage.setItem('kindling.budget', String(m));
    } catch {
      /* not important if it can't be remembered */
    }
  };

  const byKind = plan.data ? minutesByKind(plan.data.items) : {};

  return (
    <article className="mx-auto max-w-3xl p-6">
      <h1 className="text-2xl font-bold">Today</h1>
      <p className="mt-1 text-sm text-neutral-500">How much time do you have?</p>
      <div className="mt-3 flex flex-wrap gap-2" role="group" aria-label="Time budget">
        {BUDGETS.map((b) => (
          <button
            key={b.minutes}
            onClick={() => choose(b.minutes)}
            aria-pressed={minutes === b.minutes}
            className={`rounded border px-3 py-1 text-sm ${
              minutes === b.minutes
                ? 'border-neutral-900 bg-neutral-900 text-white dark:border-white dark:bg-white dark:text-neutral-900'
                : 'border-neutral-300 hover:bg-neutral-200 dark:border-neutral-700 dark:hover:bg-neutral-800'
            }`}
          >
            {b.label}
          </button>
        ))}
      </div>

      {plan.error && <p className="mt-6 text-red-600">Couldn&apos;t build today&apos;s plan.</p>}
      {!plan.data && !plan.error && <p className="mt-6">Planning…</p>}
      {plan.data && (
        <>
          <p className="mt-4 text-sm text-neutral-600 dark:text-neutral-400">
            {plan.data.planned} of {plan.data.minutes} minutes planned
            {Object.keys(byKind).length > 0 &&
              ': ' +
                Object.entries(byKind)
                  .map(([k, m]) => `${KIND_LABEL[k as TodayItem['kind']].toLowerCase()} ${m}`)
                  .join(' · ')}
          </p>
          <ol className="mt-4 space-y-3">
            {plan.data.items.map((item, i) => {
              const domain = fieldOf(item.topic_id);
              return (
                <li
                  key={`${item.kind}-${item.ref ?? item.topic_id}-${i}`}
                  className="rounded border border-neutral-200 p-3 dark:border-neutral-800"
                >
                  <div className="flex items-center gap-2 text-xs tracking-wide text-neutral-500 uppercase">
                    {domain && (
                      <span
                        className="inline-block h-2.5 w-2.5 rounded-full"
                        style={{ backgroundColor: fieldColor(domain) }}
                      />
                    )}
                    {KIND_LABEL[item.kind]} · {item.minutes} min
                    {item.topic_id && item.kind !== 'review' && (
                      <span className="ml-auto normal-case">
                        <LessonBadge ready={item.has_lesson} />
                      </span>
                    )}
                  </div>
                  <p className="mt-1 font-medium">
                    {item.kind === 'review' ? (
                      <Link className="underline" to="/reviews">
                        {item.title}
                      </Link>
                    ) : item.topic_id ? (
                      <Link
                        className="underline"
                        to={`/topics/${encodeURIComponent(item.topic_id)}`}
                      >
                        {item.title}
                      </Link>
                    ) : item.kind === 'news' ? (
                      <Link className="underline" to="/news">
                        {item.title}
                      </Link>
                    ) : (
                      item.title
                    )}
                  </p>
                  <p className="text-sm text-neutral-600 dark:text-neutral-400">{item.why}</p>
                </li>
              );
            })}
          </ol>
          {plan.data.items.length === 0 && (
            <p className="mt-6 text-sm text-neutral-500">
              Nothing to plan: every ready topic is done. Check the{' '}
              <Link className="underline" to="/graph">
                graph
              </Link>
              .
            </p>
          )}
        </>
      )}
    </article>
  );
}
