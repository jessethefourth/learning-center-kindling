import { Link, useParams } from 'react-router';
import { ApiError } from '../api/client';
import { useCertObjectives } from '../api/careers';
import type { CertObjective } from '../api/types';
import {
  Card,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  ProgressBar,
  SectionTitle,
  Tag,
  TextLink,
} from '../components/ui';
import { partHref } from '../lib/lessons';

function ObjectiveRow({ label, o }: { label: string; o: CertObjective }) {
  return (
    <li className="border-border border-b py-3 last:border-b-0">
      <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
        <Tag>{`${label} ${o.id}`}</Tag>
        <Tag tone={o.done ? 'accent' : 'muted'}>{o.done ? 'done' : 'to do'}</Tag>
        {o.quiz_questions > 0 && (
          <Tag tone="muted">{`${o.quiz_questions} quiz question${o.quiz_questions === 1 ? '' : 's'}`}</Tag>
        )}
      </div>
      <p className="mt-1">{o.title}</p>
      {o.parts.length === 0 ? (
        <p className="text-muted text-secondary mt-1">No lesson covers this objective yet.</p>
      ) : (
        <ul className="mt-1 flex flex-col">
          {o.parts.map((p) => (
            <li key={`${p.topic_id}-${p.part ?? 0}`}>
              <Link
                to={partHref(p.topic_id, p.part)}
                className="text-accent-text text-secondary inline-flex min-h-11 items-center underline-offset-4 hover:underline"
              >
                {p.topic_title}
                {p.part ? ` · Part ${p.part}` : ''}: {p.title}
              </Link>
            </li>
          ))}
        </ul>
      )}
    </li>
  );
}

/** A cert's official exam outline: each objective, the lesson parts that teach it, and progress. */
export default function CertObjectivesPage() {
  const { id = '' } = useParams();
  const data = useCertObjectives(id);

  if (data.error) {
    const missing = data.error instanceof ApiError && [404, 422].includes(data.error.status);
    return (
      <Page width="narrow">
        <TextLink to="/careers">← Careers</TextLink>
        <Notice tone="danger">
          {missing ? 'No exam outline for this certification.' : 'Couldn’t load the objectives.'}
        </Notice>
      </Page>
    );
  }
  if (!data.data)
    return (
      <Page width="narrow">
        <TextLink to="/careers">← Careers</TextLink>
        <PageSkeleton />
      </Page>
    );

  const c = data.data;
  return (
    <Page width="narrow">
      <TextLink to="/careers">← Careers</TextLink>
      <PageHeader
        eyebrow={[c.short_title, c.exam_code, c.owner_status].filter(Boolean).join(' · ')}
        title={`${c.title} objectives`}
        description="The official exam outline. An objective is done when every topic that teaches it is practiced, mastered or tested out. Weights are each domain's share of the exam."
      />
      <Card>
        <div className="flex justify-between font-mono text-label">
          <span>objectives done</span>
          <span>
            {c.objectives_done}/{c.objectives_total}
          </span>
        </div>
        <div className="mt-2">
          <ProgressBar
            value={c.objectives_total ? c.objectives_done / c.objectives_total : 0}
            label={`${c.objectives_done} of ${c.objectives_total} objectives done`}
          />
        </div>
      </Card>
      {c.domains.map((d) => (
        <section key={d.id} className="mt-8">
          <SectionTitle>
            {d.id} {d.title}{' '}
            <span className="text-muted font-mono text-label">· {d.weight}% of the exam</span>
          </SectionTitle>
          <Card>
            <ul>
              {d.objectives.map((o) => (
                <ObjectiveRow key={o.id} label={c.short_title} o={o} />
              ))}
            </ul>
          </Card>
        </section>
      ))}
    </Page>
  );
}
