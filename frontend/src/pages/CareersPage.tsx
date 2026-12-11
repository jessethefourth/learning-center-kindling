import { useState } from 'react';
import { Link } from 'react-router';
import { useCareers } from '../api/careers';
import { useDomains } from '../api/kb';
import type { CareerProgress } from '../api/types';
import CertChip from '../components/CertChip';
import { MasteryDot } from '../components/MasteryLegend';
import { fieldColor } from '../lib/graphElements';
import { safeHref } from '../lib/news';

function CareerCard({ c }: { c: CareerProgress }) {
  const domains = useDomains();
  const domain = (id: string) => domains.data?.find((d) => d.id === id);
  return (
    <li className="rounded border border-neutral-200 p-4 dark:border-neutral-800">
      <div className="flex flex-wrap items-start justify-between gap-2">
        <div>
          <h2 className="font-semibold">{c.title}</h2>
          <p className="mt-0.5 flex flex-wrap items-center gap-2 text-xs text-neutral-500">
            {c.fields.map((f) => (
              <span key={f} className="inline-flex items-center gap-1">
                <span
                  className="inline-block h-2 w-2 rounded-full"
                  style={{ backgroundColor: fieldColor(domain(f)) }}
                />
                {domain(f)?.title ?? f}
              </span>
            ))}
          </p>
        </div>
        <p className="text-right text-xs text-neutral-500">
          Your priority: {Math.round(c.priority * 5)}/5
          <br />
          Barrier: tier {c.barrier_tier} ({c.barrier_name})
          <br />
          Usefulness: civic {c.usefulness.civic}/5 · demand {c.usefulness.demand}/5
        </p>
      </div>

      <div className="mt-3">
        <div className="flex justify-between text-sm">
          <span>Readiness</span>
          <span className="tabular-nums">
            {c.readiness_percent}% · {c.hours_done} of {c.hours_total} h · {c.topics_done}/
            {c.topics_total} topics
          </span>
        </div>
        <div
          className="mt-1 h-2 overflow-hidden rounded bg-neutral-200 dark:bg-neutral-800"
          role="progressbar"
          aria-valuenow={c.readiness_percent}
          aria-valuemin={0}
          aria-valuemax={100}
        >
          <div className="h-full bg-green-600" style={{ width: `${c.readiness_percent}%` }} />
        </div>
        <p className="mt-1 text-xs text-neutral-500">
          Counts the career&apos;s required topics and the foundations they build on, weighted by
          hours.
        </p>
      </div>

      {c.next_topics.length > 0 && (
        <div className="mt-3">
          <p className="text-sm font-medium">Next on this path</p>
          <ul className="mt-1 flex flex-wrap gap-2 text-sm">
            {c.next_topics.map((t) => (
              <li key={t.id}>
                <Link
                  to={`/topics/${encodeURIComponent(t.id)}`}
                  className={`inline-flex items-center gap-1 rounded border px-2 py-0.5 ${
                    t.ready
                      ? 'border-neutral-400'
                      : 'border-dashed border-neutral-300 text-neutral-500 dark:border-neutral-700'
                  }`}
                  title={t.ready ? 'Ready to start' : 'Needs a prerequisite first'}
                >
                  <MasteryDot state={t.state} color={fieldColor(domain(t.id.split('.')[0]))} />
                  {t.title}
                </Link>
              </li>
            ))}
          </ul>
        </div>
      )}

      {(c.stages.length > 0 || c.certs.length > 0) && (
        <div className="mt-3">
          <p className="text-sm font-medium">Certification roadmap</p>
          {c.stages.length > 0 ? (
            <ol className="mt-1 space-y-1 text-sm">
              {c.stages.map((s, i) => (
                <li key={s.title} className="flex flex-wrap items-center gap-2">
                  <span className="text-neutral-500">{i + 1}.</span>
                  <span>{s.title}</span>
                  {s.certs.map((cert) => (
                    <CertChip key={cert.id} cert={cert} />
                  ))}
                </li>
              ))}
            </ol>
          ) : (
            <div className="mt-1 flex flex-wrap gap-2">
              {c.certs.map((cert) => (
                <CertChip key={cert.id} cert={cert} />
              ))}
            </div>
          )}
        </div>
      )}

      {c.licensing && (
        <p className="mt-3 rounded bg-amber-500/10 p-2 text-sm">
          <span className="font-medium">Licensing: </span>
          {c.licensing}
        </p>
      )}
      <p className="mt-2 text-xs text-neutral-500">
        {c.verified ? (
          <>
            Verified {c.verified_on} ·{' '}
            {c.sources.map((s, i) => (
              <span key={s}>
                {i > 0 && ' · '}
                <a
                  className="underline"
                  href={safeHref(s)}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {new URL(s).hostname}
                </a>
              </span>
            ))}
          </>
        ) : (
          'Career details are unverified: a first sketch, not checked against sources yet.'
        )}
      </p>
    </li>
  );
}

export default function CareersPage() {
  const careers = useCareers();
  const [view, setView] = useState<'all' | 'overlap'>('all');
  if (careers.error) return <p className="p-6 text-red-600">Couldn&apos;t load careers.</p>;
  if (!careers.data) return <p className="p-6">Loading…</p>;
  const shown = view === 'all' ? careers.data : careers.data.filter((c) => c.overlap);
  const tab = (v: typeof view) =>
    `rounded px-3 py-1 text-sm ${view === v ? 'bg-neutral-900 text-white dark:bg-white dark:text-neutral-900' : 'hover:bg-neutral-200 dark:hover:bg-neutral-800'}`;
  return (
    <article className="mx-auto max-w-4xl p-6">
      <h1 className="text-2xl font-bold">Careers</h1>
      <p className="mt-1 text-sm text-neutral-500">
        Sorted by the priority you gave each one. Click a certification to see its verified facts.
      </p>
      <div className="mt-3 flex gap-2" role="tablist">
        <button
          role="tab"
          aria-selected={view === 'all'}
          className={tab('all')}
          onClick={() => setView('all')}
        >
          All careers
        </button>
        <button
          role="tab"
          aria-selected={view === 'overlap'}
          className={tab('overlap')}
          onClick={() => setView('overlap')}
        >
          IT + electrical overlap
        </button>
      </div>
      {view === 'overlap' && (
        <p className="mt-3 text-sm">
          Careers that use both sides of your toolbox: networking and security knowledge together
          with electrical work.
        </p>
      )}
      <ul className="mt-4 space-y-4">
        {shown.map((c) => (
          <CareerCard key={c.id} c={c} />
        ))}
      </ul>
    </article>
  );
}
