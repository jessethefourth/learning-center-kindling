import { useState } from 'react';
import { useCareers } from '../api/careers';
import { useDomains } from '../api/kb';
import type { CareerProgress } from '../api/types';
import CertChip from '../components/CertChip';
import { MasteryDot } from '../components/MasteryLegend';
import {
  Card,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  Panel,
  ProgressBar,
  Segmented,
  TopicChip,
} from '../components/ui';
import { fieldColor } from '../lib/graphElements';
import { safeHref } from '../lib/news';

function CareerCard({ c }: { c: CareerProgress }) {
  const domains = useDomains();
  const domain = (id: string) => domains.data?.find((d) => d.id === id);
  return (
    <Card as="li">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div className="min-w-0">
          <h2 className="text-section font-semibold">{c.title}</h2>
          <p className="text-muted text-secondary mt-1 flex flex-wrap items-center gap-x-3 gap-y-1">
            {c.fields.map((f) => (
              <span key={f} className="inline-flex items-center gap-1">
                <span
                  aria-hidden
                  className="inline-block h-2 w-2 rounded-full"
                  style={{ backgroundColor: fieldColor(domain(f)) }}
                />
                {domain(f)?.title ?? f}
              </span>
            ))}
          </p>
        </div>
        <dl className="text-muted grid grid-cols-[auto_auto] gap-x-3 font-mono text-label">
          <dt>priority</dt>
          <dd className="text-text">{Math.round(c.priority * 5)}/5</dd>
          <dt>barrier</dt>
          <dd className="text-text">
            tier {c.barrier_tier} · {c.barrier_name}
          </dd>
          <dt>usefulness</dt>
          <dd className="text-text">
            civic {c.usefulness.civic}/5 · demand {c.usefulness.demand}/5
          </dd>
        </dl>
      </div>

      <div className="mt-4">
        <div className="mb-2 flex flex-wrap justify-between gap-x-3 font-mono text-label">
          <span>readiness</span>
          <span>
            {c.readiness_percent}% · {c.hours_done}/{c.hours_total} h · {c.topics_done}/
            {c.topics_total} topics
          </span>
        </div>
        <ProgressBar value={c.readiness_percent / 100} label={`${c.title} readiness`} />
        <p className="text-muted text-label mt-2">
          Counts the career&apos;s required topics and the foundations they build on, weighted by
          hours.
        </p>
      </div>

      {c.next_topics.length > 0 && (
        <div className="mt-4">
          <p className="font-semibold">Next on this path</p>
          <ul className="mt-2 flex flex-wrap gap-2">
            {c.next_topics.map((t) => (
              <li key={t.id}>
                <TopicChip
                  id={t.id}
                  label={t.title}
                  dashed={!t.ready}
                  title={t.ready ? 'Ready to start' : 'Needs a prerequisite first'}
                >
                  <MasteryDot state={t.state} color={fieldColor(domain(t.id.split('.')[0]))} />
                </TopicChip>
              </li>
            ))}
          </ul>
        </div>
      )}

      {(c.stages.length > 0 || c.certs.length > 0) && (
        <div className="mt-4">
          <p className="font-semibold">Certification roadmap</p>
          {c.stages.length > 0 ? (
            <ol className="mt-2 space-y-2">
              {c.stages.map((s, i) => (
                <li key={s.title} className="flex flex-wrap items-center gap-2">
                  <span className="text-accent font-mono">{String(i + 1).padStart(2, '0')}</span>
                  <span>{s.title}</span>
                  {s.certs.map((cert) => (
                    <CertChip key={cert.id} cert={cert} />
                  ))}
                </li>
              ))}
            </ol>
          ) : (
            <div className="mt-2 flex flex-wrap gap-2">
              {c.certs.map((cert) => (
                <CertChip key={cert.id} cert={cert} />
              ))}
            </div>
          )}
        </div>
      )}

      {c.licensing && (
        <Panel raised className="text-secondary mt-4">
          <span className="font-semibold">Licensing: </span>
          {c.licensing}
        </Panel>
      )}
      <p className="text-muted text-label mt-3">
        {c.verified ? (
          <>
            Verified <span className="font-mono">{c.verified_on}</span> ·{' '}
            {c.sources.map((s, i) => (
              <span key={s}>
                {i > 0 && ' · '}
                <a href={safeHref(s)} target="_blank" rel="noopener noreferrer">
                  {new URL(s).hostname}
                </a>
              </span>
            ))}
          </>
        ) : (
          'Career details are unverified: a first sketch, not checked against sources yet.'
        )}
      </p>
    </Card>
  );
}

const VIEWS = [
  { value: 'all', label: 'All careers' },
  { value: 'overlap', label: 'IT + electrical overlap' },
] as const;

export default function CareersPage() {
  const careers = useCareers();
  const [view, setView] = useState<'all' | 'overlap'>('all');
  const shown = view === 'all' ? careers.data : careers.data?.filter((c) => c.overlap);
  return (
    <Page>
      <PageHeader
        title="Careers"
        description="Sorted by the priority you gave each one. Click a certification to see its verified facts."
        actions={
          <Segmented label="Which careers" options={VIEWS} value={view} onChange={setView} />
        }
      />
      {view === 'overlap' && (
        <p className="text-muted text-secondary mb-4">
          Careers that use both sides of your toolbox: networking and security knowledge together
          with electrical work.
        </p>
      )}
      {careers.error && <Notice tone="danger">Couldn&apos;t load careers.</Notice>}
      {!careers.data && !careers.error && <PageSkeleton />}
      <ul className="space-y-4">
        {shown?.map((c) => (
          <CareerCard key={c.id} c={c} />
        ))}
      </ul>
    </Page>
  );
}
