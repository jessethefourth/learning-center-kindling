import { Link, useParams } from 'react-router';
import { ApiError } from '../api/client';
import { useDomains, useTopic, useTopics } from '../api/kb';
import type { TopicRef } from '../api/types';
import ProgressPanel from '../components/ProgressPanel';
import { useContentIndex, useLesson } from '../api/learn';
import LessonBody from '../components/LessonBody';
import QuizRunner from '../components/QuizRunner';
import {
  Card,
  EmptyState,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  SectionTitle,
  Tag,
  TextLink,
  TopicChip,
} from '../components/ui';
import { fieldColor } from '../lib/graphElements';

function TopicLinks({ items, empty }: { items: TopicRef[]; empty: string }) {
  if (items.length === 0) return <p className="text-muted text-secondary">{empty}</p>;
  return (
    <ul className="flex flex-wrap gap-2">
      {items.map((t) => (
        <li key={t.id}>
          <TopicChip id={t.id} label={t.title} />
        </li>
      ))}
    </ul>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="mt-8">
      <SectionTitle>{title}</SectionTitle>
      {children}
    </section>
  );
}

export default function TopicPage() {
  const { id = '' } = useParams();
  const detail = useTopic(id);
  const domains = useDomains();
  const allTopics = useTopics();
  const content = useContentIndex();
  const hasLesson = content.data?.topic_lessons.includes(id) ?? false;
  const hasQuiz = content.data?.quizzes.includes(id) ?? false;
  const lesson = useLesson('topic', id, hasLesson);

  if (detail.error) {
    const notFound = detail.error instanceof ApiError && [404, 422].includes(detail.error.status);
    return (
      <Page width="narrow">
        <TextLink to="/graph">← Graph</TextLink>
        <Notice tone="danger">
          {notFound ? 'No topic with that id.' : 'Couldn’t load this topic.'}
        </Notice>
      </Page>
    );
  }
  if (!detail.data)
    return (
      <Page width="narrow">
        <TextLink to="/graph">← Graph</TextLink>
        <PageSkeleton />
      </Page>
    );

  const { topic, prereqs, unlocks, unlocks_total, bridges, careers, certifications } = detail.data;
  const domain = domains.data?.find((d) => d.id === topic.field);
  const titles = new Map((allTopics.data ?? []).map((t) => [t.id, t.title]));

  return (
    <Page width="narrow">
      <TextLink to="/graph">← Graph</TextLink>
      <PageHeader
        eyebrow={
          <span className="inline-flex items-center gap-2">
            <span
              aria-hidden
              className="inline-block h-3 w-3 rounded-full"
              style={{ backgroundColor: fieldColor(domain) }}
            />
            {domain?.title ?? topic.field} · {topic.id}
          </span>
        }
        title={topic.title}
        description={topic.summary}
      />

      <Card>
        <dl className="grid grid-cols-3 gap-4">
          <div>
            <dt className="text-muted font-mono text-label">difficulty</dt>
            <dd className="font-mono">{topic.difficulty}/5</dd>
          </div>
          <div>
            <dt className="text-muted font-mono text-label">time</dt>
            <dd className="font-mono">~{topic.est_hours}h</dd>
          </div>
          <div>
            <dt className="text-muted font-mono text-label">unlocks</dt>
            <dd className="font-mono">{unlocks_total} topics</dd>
          </div>
        </dl>
      </Card>
      <p className="text-secondary mt-3">
        <span className="text-muted">Usefulness (0–5): </span>
        everyday life {topic.utility.everyday} · helping others {topic.utility.civic} · job demand{' '}
        {topic.utility.demand}
      </p>
      <p className="mt-3">
        <Tag tone={hasLesson ? 'accent' : 'muted'}>
          {hasLesson
            ? `lesson ready${lesson.data ? ` · ~${lesson.data.est_minutes} min` : ''}${hasQuiz ? ' · quiz' : ''}`
            : 'no lesson written for this topic yet'}
        </Tag>
      </p>
      <Section title="Lesson">
        {hasLesson && lesson.data ? (
          <LessonBody lesson={lesson.data} />
        ) : hasLesson ? (
          <PageSkeleton rows={2} />
        ) : (
          <EmptyState title="No lesson written for this topic yet." />
        )}
      </Section>
      <Section title="Quiz">
        {hasQuiz ? (
          <QuizRunner key={id} quizId={id} allowTestOut />
        ) : (
          <p className="text-muted text-secondary">No quiz for this topic yet.</p>
        )}
      </Section>
      <Section title="Your progress">
        <ProgressPanel topicId={topic.id} color={fieldColor(domain)} />
      </Section>
      {topic.baseline === 'aplus' && (
        <Notice tone="success" className="mt-3">
          Covered by your CompTIA A+.
        </Notice>
      )}
      {topic.utility_note && <p className="text-muted text-label mt-2">{topic.utility_note}</p>}

      <Section title="Learn these first">
        <TopicLinks items={prereqs} empty="Nothing: you can start here." />
      </Section>
      <Section title="This unlocks">
        <TopicLinks items={unlocks} empty="Nothing yet: it's the end of its chain." />
      </Section>
      <Section title="Bridges">
        {bridges.length === 0 ? (
          <p className="text-muted text-secondary">Not part of a bridge yet.</p>
        ) : (
          <ul className="space-y-3">
            {bridges.map((b) => (
              <Card as="li" key={b.id} className="border-bridge">
                <p className="text-bridge-text font-semibold">{b.title}</p>
                <p className="text-secondary mt-1">{b.why}</p>
                <p className="text-muted text-label mt-2">
                  Connects:{' '}
                  {b.connects.map((c, i) => (
                    <span key={c}>
                      {i > 0 && ', '}
                      {c === topic.id ? (
                        <strong className="text-text">{topic.title}</strong>
                      ) : (
                        <Link to={`/topics/${encodeURIComponent(c)}`}>{titles.get(c) ?? c}</Link>
                      )}
                    </span>
                  ))}
                </p>
              </Card>
            ))}
          </ul>
        )}
      </Section>
      <Section title="Careers that need it">
        {careers.length === 0 ? (
          <p className="text-muted text-secondary">None listed.</p>
        ) : (
          <ul className="text-secondary list-disc space-y-1 pl-6">
            {careers.map((c) => (
              <li key={c.id}>{c.title}</li>
            ))}
          </ul>
        )}
      </Section>
      <Section title="Certifications">
        {certifications.length === 0 ? (
          <p className="text-muted text-secondary">None listed.</p>
        ) : (
          <ul className="text-secondary list-disc space-y-1 pl-6">
            {certifications.map((c) => (
              <li key={c.id}>{c.title}</li>
            ))}
          </ul>
        )}
      </Section>
    </Page>
  );
}
