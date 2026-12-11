import { Link, useParams } from 'react-router';
import { ApiError } from '../api/client';
import { useDomains, useTopic, useTopics } from '../api/kb';
import type { TopicRef } from '../api/types';
import ProgressPanel from '../components/ProgressPanel';
import { useContentIndex, useLesson } from '../api/learn';
import LessonBody from '../components/LessonBody';
import QuizRunner from '../components/QuizRunner';
import { fieldColor } from '../lib/graphElements';

function TopicLinks({ items, empty }: { items: TopicRef[]; empty: string }) {
  if (items.length === 0) return <p className="text-sm text-neutral-500">{empty}</p>;
  return (
    <ul className="flex flex-wrap gap-2">
      {items.map((t) => (
        <li key={t.id}>
          <Link
            to={`/topics/${encodeURIComponent(t.id)}`}
            className="inline-block rounded border border-neutral-300 px-2 py-0.5 text-sm hover:bg-neutral-200 dark:border-neutral-700 dark:hover:bg-neutral-800"
          >
            {t.title}
          </Link>
        </li>
      ))}
    </ul>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="mt-6">
      <h2 className="mb-2 text-sm font-semibold tracking-wide text-neutral-500 uppercase">
        {title}
      </h2>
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
      <div className="p-6">
        <p className="text-red-600">
          {notFound ? 'No topic with that id.' : 'Couldn’t load this topic.'}
        </p>
        <Link className="text-indigo-600 underline" to="/graph">
          Back to the graph
        </Link>
      </div>
    );
  }
  if (!detail.data) return <p className="p-6">Loading…</p>;

  const { topic, prereqs, unlocks, unlocks_total, bridges, careers, certifications } = detail.data;
  const domain = domains.data?.find((d) => d.id === topic.field);
  const titles = new Map((allTopics.data ?? []).map((t) => [t.id, t.title]));

  return (
    <article className="mx-auto max-w-3xl p-6">
      <Link className="text-sm text-indigo-600 underline" to="/graph">
        ← Graph
      </Link>
      <p className="mt-4 flex items-center gap-2 text-sm">
        <span
          className="inline-block h-3 w-3 rounded-full"
          style={{ backgroundColor: fieldColor(domain) }}
        />
        {domain?.title ?? topic.field}
        <span className="text-neutral-500">· {topic.id}</span>
      </p>
      <h1 className="mt-1 text-2xl font-bold">{topic.title}</h1>
      <p className="mt-2 text-lg">{topic.summary}</p>

      <dl className="mt-4 grid grid-cols-3 gap-3 text-sm">
        <div>
          <dt className="text-neutral-500">Difficulty</dt>
          <dd>{topic.difficulty} / 5</dd>
        </div>
        <div>
          <dt className="text-neutral-500">Time</dt>
          <dd>~{topic.est_hours} h</dd>
        </div>
        <div>
          <dt className="text-neutral-500">Unlocks</dt>
          <dd>{unlocks_total} topics</dd>
        </div>
      </dl>
      <p className="mt-3 text-sm">
        <span className="text-neutral-500">Usefulness (0–5): </span>
        everyday life {topic.utility.everyday} · helping others {topic.utility.civic} · job demand{' '}
        {topic.utility.demand}
      </p>
      <p
        className={`mt-3 inline-block rounded px-2 py-0.5 text-sm ${
          hasLesson
            ? 'bg-green-600/10 text-green-800 dark:text-green-300'
            : 'bg-neutral-200 text-neutral-600 dark:bg-neutral-800 dark:text-neutral-400'
        }`}
      >
        {hasLesson
          ? `Lesson ready${lesson.data ? ` · about ${lesson.data.est_minutes} min` : ''}${hasQuiz ? ' · quiz' : ''}`
          : 'No lesson written for this topic yet'}
      </p>
      <Section title="Lesson">
        {hasLesson && lesson.data ? (
          <LessonBody lesson={lesson.data} />
        ) : (
          <p className="text-sm text-neutral-500">
            {hasLesson ? 'Loading…' : 'No lesson written for this topic yet.'}
          </p>
        )}
      </Section>
      <Section title="Quiz">
        {hasQuiz ? (
          <QuizRunner key={id} quizId={id} allowTestOut />
        ) : (
          <p className="text-sm text-neutral-500">No quiz for this topic yet.</p>
        )}
      </Section>
      <Section title="Your progress">
        <ProgressPanel topicId={topic.id} color={fieldColor(domain)} />
      </Section>
      {topic.baseline === 'aplus' && (
        <p className="mt-2 text-sm text-green-700 dark:text-green-400">
          Covered by your CompTIA A+.
        </p>
      )}
      {topic.utility_note && <p className="mt-2 text-xs text-neutral-500">{topic.utility_note}</p>}

      <Section title="Learn these first">
        <TopicLinks items={prereqs} empty="Nothing: you can start here." />
      </Section>
      <Section title="This unlocks">
        <TopicLinks items={unlocks} empty="Nothing yet: it's the end of its chain." />
      </Section>
      <Section title="Bridges">
        {bridges.length === 0 ? (
          <p className="text-sm text-neutral-500">Not part of a bridge yet.</p>
        ) : (
          <ul className="space-y-3">
            {bridges.map((b) => (
              <li key={b.id} className="rounded border border-yellow-400/60 p-3">
                <p className="font-medium">{b.title}</p>
                <p className="text-sm">{b.why}</p>
                <p className="mt-1 text-xs text-neutral-500">
                  Connects:{' '}
                  {b.connects.map((c, i) => (
                    <span key={c}>
                      {i > 0 && ', '}
                      {c === topic.id ? (
                        <strong>{topic.title}</strong>
                      ) : (
                        <Link className="underline" to={`/topics/${encodeURIComponent(c)}`}>
                          {titles.get(c) ?? c}
                        </Link>
                      )}
                    </span>
                  ))}
                </p>
              </li>
            ))}
          </ul>
        )}
      </Section>
      <Section title="Careers that need it">
        {careers.length === 0 ? (
          <p className="text-sm text-neutral-500">None listed.</p>
        ) : (
          <ul className="list-disc pl-5 text-sm">
            {careers.map((c) => (
              <li key={c.id}>{c.title}</li>
            ))}
          </ul>
        )}
      </Section>
      <Section title="Certifications">
        {certifications.length === 0 ? (
          <p className="text-sm text-neutral-500">None listed.</p>
        ) : (
          <ul className="list-disc pl-5 text-sm">
            {certifications.map((c) => (
              <li key={c.id}>{c.title}</li>
            ))}
          </ul>
        )}
      </Section>
    </article>
  );
}
