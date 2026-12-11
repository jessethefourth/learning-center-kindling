import { Link, useParams } from 'react-router';
import { useContentIndex, useLesson } from '../api/learn';
import LessonBody from '../components/LessonBody';
import QuizRunner from '../components/QuizRunner';

/** The lessons written while building Kindling: the owner's saved-for-later homework. */
export function BuildLessonsPage() {
  const index = useContentIndex();
  if (index.error) return <p className="p-6 text-red-600">Couldn&apos;t load lessons.</p>;
  if (!index.data) return <p className="p-6">Loading…</p>;
  return (
    <article className="mx-auto max-w-3xl p-6">
      <h1 className="text-2xl font-bold">Build lessons</h1>
      <p className="mt-1 text-sm text-neutral-500">
        How this app was built, one phase at a time. Each has a lesson, a quiz and a “Try it” lab.
        Go in order: each builds on the one before.
      </p>
      <ol className="mt-4 space-y-2">
        {index.data.build_lessons.map((b) => (
          <li key={b.id} className="rounded border border-neutral-200 p-3 dark:border-neutral-800">
            <Link className="font-medium underline" to={`/build/${encodeURIComponent(b.id)}`}>
              Phase {b.phase}: {b.title}
            </Link>
            <p className="text-xs text-neutral-500">
              ~{b.est_minutes} min{b.has_quiz ? ' · quiz' : ''}
            </p>
          </li>
        ))}
      </ol>
    </article>
  );
}

export function BuildLessonPage() {
  const { id = '' } = useParams();
  const index = useContentIndex();
  const lesson = useLesson('build', id);
  const info = index.data?.build_lessons.find((b) => b.id === id);

  if (lesson.error) return <p className="p-6 text-red-600">Couldn&apos;t load this lesson.</p>;
  if (lesson.data === null) return <p className="p-6">No lesson with that id.</p>;
  if (!lesson.data) return <p className="p-6">Loading…</p>;
  return (
    <article className="mx-auto max-w-3xl p-6">
      <Link className="text-sm text-indigo-600 underline" to="/build">
        ← Build lessons
      </Link>
      <h1 className="mt-3 text-2xl font-bold">
        {info ? `Phase ${info.phase}: ` : ''}
        {lesson.data.title}
      </h1>
      <LessonBody lesson={lesson.data} />
      {info?.has_quiz && (
        <section className="mt-8">
          <h2 className="mb-3 text-xl font-semibold">Quiz</h2>
          <QuizRunner quizId={id} allowTestOut={false} />
        </section>
      )}
    </article>
  );
}
