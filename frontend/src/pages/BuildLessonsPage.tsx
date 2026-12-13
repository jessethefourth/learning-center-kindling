import { useParams } from 'react-router';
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
  TaskRow,
  TextLink,
  ButtonLink,
} from '../components/ui';
import { queueNumber } from '../lib/today';

/** The lessons written while building Kindling: the owner's saved-for-later homework. */
export function BuildLessonsPage() {
  const index = useContentIndex();
  return (
    <Page width="narrow">
      <PageHeader
        title="Build lessons"
        description="How this app was built, one phase at a time. Each has a lesson, a quiz and a “Try it” lab. Go in order: each builds on the one before."
      />
      {index.error && <Notice tone="danger">Couldn&apos;t load lessons.</Notice>}
      {!index.data && !index.error && <PageSkeleton />}
      {index.data && (
        <Card pad={false}>
          <ol>
            {index.data.build_lessons.map((b, i) => (
              <TaskRow
                key={b.id}
                number={queueNumber(i)}
                title={`Phase ${b.phase}: ${b.title}`}
                subtitle={b.has_quiz ? 'lesson · quiz' : 'lesson'}
                minutes={b.est_minutes}
                action={<ButtonLink to={`/build/${encodeURIComponent(b.id)}`}>Open</ButtonLink>}
              />
            ))}
          </ol>
        </Card>
      )}
    </Page>
  );
}

export function BuildLessonPage() {
  const { id = '' } = useParams();
  const index = useContentIndex();
  const lesson = useLesson('build', id);
  const info = index.data?.build_lessons.find((b) => b.id === id);

  return (
    <Page width="narrow">
      <TextLink to="/build">← Build lessons</TextLink>
      {lesson.error && <Notice tone="danger">Couldn&apos;t load this lesson.</Notice>}
      {lesson.data === null && <EmptyState title="No lesson with that id." />}
      {lesson.data === undefined && !lesson.error && <PageSkeleton />}
      {lesson.data && (
        <>
          <PageHeader
            eyebrow={info ? `phase ${info.phase}` : undefined}
            title={lesson.data.title}
          />
          <LessonBody lesson={lesson.data} />
          {info?.has_quiz && (
            <section className="mt-8">
              <SectionTitle>Quiz</SectionTitle>
              <QuizRunner quizId={id} allowTestOut={false} />
            </section>
          )}
        </>
      )}
    </Page>
  );
}
