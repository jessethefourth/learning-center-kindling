import { useState } from 'react';
import { Link } from 'react-router';
import { useCertReadiness } from '../api/careers';
import { useNews } from '../api/news';
import { useToday } from '../api/recommend';
import type { TodayItem } from '../api/types';
import {
  ButtonLink,
  Card,
  CardHeader,
  EmptyState,
  Notice,
  Page,
  PageHeader,
  ProgressBar,
  Segmented,
  Skeleton,
  Tag,
  TaskRow,
} from '../components/ui';
import { BUDGETS } from '../lib/factors';
import { safeHref } from '../lib/news';
import { dateLine, queueNumber, rowAction } from '../lib/today';

const BUDGET_OPTIONS = BUDGETS.map((b) => ({ value: b.minutes, label: b.label }));

function loadBudget(): number {
  try {
    const saved = Number(localStorage.getItem('kindling.budget'));
    return BUDGETS.some((b) => b.minutes === saved) ? saved : 30;
  } catch {
    return 30; // storage blocked: fall back to the default
  }
}

function QueueRow({ item, index }: { item: TodayItem; index: number }) {
  const action = rowAction(item);
  return (
    <TaskRow
      number={queueNumber(index)}
      tone={item.kind === 'bridge' ? 'bridge' : 'accent'}
      title={item.title}
      subtitle={
        <>
          {item.topic_id && item.kind !== 'review' && (
            <>
              <span className="font-mono">{item.topic_id}</span>
              {' · '}
            </>
          )}
          {item.why}
          {item.topic_id && item.kind !== 'review' && !item.has_lesson && ' · no lesson yet'}
        </>
      }
      minutes={item.minutes}
      action={
        <ButtonLink to={action.to} variant={action.variant}>
          {action.label}
        </ButtonLink>
      }
    />
  );
}

function Queue({ minutes }: { minutes: number }) {
  const plan = useToday(minutes);
  return (
    <Card pad={false} aria-busy={plan.isFetching}>
      <div className="border-border text-muted flex justify-between border-b px-4 py-3 font-mono text-label">
        <span>queue</span>
        <span>{plan.data ? `${plan.data.planned} min planned` : '…'}</span>
      </div>
      {plan.error && (
        <Notice tone="danger" className="px-4 py-3">
          Couldn&apos;t build today&apos;s plan.
        </Notice>
      )}
      {!plan.data && !plan.error && (
        <ul aria-hidden>
          {[0, 1, 2].map((i) => (
            <li key={i} className="border-border flex items-center gap-4 border-b px-4 py-3">
              <Skeleton className="h-4 w-8" />
              <div className="flex-1 space-y-2">
                <Skeleton className="h-4 w-1/2" />
                <Skeleton className="h-3 w-1/3" />
              </div>
              <Skeleton className="h-12 w-24" />
            </li>
          ))}
        </ul>
      )}
      {plan.data && plan.data.items.length > 0 && (
        // While a new budget loads, the old plan stays (keepPreviousData), slightly dimmed.
        <ol className={`transition-opacity ${plan.isPlaceholderData ? 'opacity-60' : ''}`}>
          {plan.data.items.map((item, i) => (
            <QueueRow
              key={`${item.kind}-${item.ref ?? item.topic_id}-${i}`}
              item={item}
              index={i}
            />
          ))}
        </ol>
      )}
      {plan.data && plan.data.items.length === 0 && (
        <div className="p-4">
          <EmptyState title="Nothing to plan">
            Every ready topic is done. Look for what&apos;s next on the{' '}
            <Link to="/graph">graph</Link>.
          </EmptyState>
        </div>
      )}
    </Card>
  );
}

function NewsCard() {
  const news = useNews({});
  const tagged = (news.data ?? []).filter((n) => n.topics.length > 0).slice(0, 3);
  return (
    <Card aria-busy={news.isLoading}>
      <CardHeader title="News · tagged to your graph" aside={<Link to="/news">all news</Link>} />
      {news.error && (
        <Notice tone="danger" className="mt-3">
          Couldn&apos;t load news.
        </Notice>
      )}
      {news.isLoading && (
        <div className="mt-3 space-y-4">
          {[0, 1, 2].map((i) => (
            <div key={i} className="space-y-2">
              <Skeleton className="h-4 w-full" />
              <Skeleton className="h-3 w-1/3" />
            </div>
          ))}
        </div>
      )}
      {news.data && tagged.length === 0 && (
        <div className="mt-3">
          <EmptyState title="No tagged stories yet">
            The hourly update tags stories to your topics. You can also refresh on the{' '}
            <Link to="/news">News</Link> page.
          </EmptyState>
        </div>
      )}
      <ul className="mt-2">
        {tagged.map((n) => {
          const href = safeHref(n.url);
          return (
            <li key={n.id} className="border-border border-b py-3 last:border-b-0">
              {/* Feed text is plain text and React shows it as text: nothing in it can run. */}
              {href ? (
                <a
                  className="text-text hover:text-accent-text no-underline"
                  href={href}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {n.title}
                </a>
              ) : (
                <p>{n.title}</p>
              )}
              <p className="mt-1">
                <Tag>{n.topics.join(' · ')}</Tag>
              </p>
            </li>
          );
        })}
      </ul>
    </Card>
  );
}

function CertCard() {
  const certs = useCertReadiness();
  return (
    <Card aria-busy={certs.isLoading}>
      <CardHeader title="Cert readiness" aside="topics done / listed" />
      {certs.error && (
        <Notice tone="danger" className="mt-3">
          Couldn&apos;t load readiness.
        </Notice>
      )}
      <ul className="mt-4 space-y-4">
        {certs.isLoading &&
          [0, 1, 2].map((i) => (
            <li key={i} className="space-y-2">
              <Skeleton className="h-4 w-1/2" />
              <Skeleton className="h-2 w-full" />
            </li>
          ))}
        {certs.data?.map((c) => (
          <li key={c.id}>
            <div className="flex flex-wrap justify-between gap-x-3 font-mono text-label">
              <span>
                {c.has_objectives ? (
                  <Link
                    to={`/certs/${encodeURIComponent(c.id)}`}
                    className="text-accent-text underline-offset-4 hover:underline"
                  >
                    {c.title.toLowerCase()}
                  </Link>
                ) : (
                  c.title.toLowerCase()
                )}
                {!c.verified && <span className="text-muted"> · unverified</span>}
              </span>
              <span>
                {c.topics_done}/{c.topics_total}
              </span>
            </div>
            <div className="mt-2">
              <ProgressBar
                value={c.topics_total ? c.topics_done / c.topics_total : 0}
                label={`${c.title}: ${c.topics_done} of ${c.topics_total} topics done`}
              />
            </div>
          </li>
        ))}
      </ul>
      {certs.data?.length === 0 && (
        <EmptyState title="No certs marked as goals">
          Set <code>owner_status: studying</code> or <code>planned</code> in{' '}
          <code>kb/certifications.yaml</code>.
        </EmptyState>
      )}
    </Card>
  );
}

export default function TodayPage() {
  const [minutes, setMinutes] = useState(loadBudget);

  const choose = (m: number) => {
    setMinutes(m);
    try {
      localStorage.setItem('kindling.budget', String(m));
    } catch {
      /* not important if it can't be remembered */
    }
  };

  return (
    <Page>
      <PageHeader
        eyebrow={dateLine(new Date())}
        title={`Today · ${minutes} min`}
        actions={
          <Segmented
            label="Time available"
            options={BUDGET_OPTIONS}
            value={minutes}
            onChange={choose}
          />
        }
      />
      <div className="space-y-6">
        <Queue minutes={minutes} />
        <div className="grid grid-cols-[repeat(auto-fit,minmax(min(100%,18rem),1fr))] gap-4">
          <NewsCard />
          <CertCard />
        </div>
      </div>
    </Page>
  );
}
