import { useState } from 'react';
import { useParams } from 'react-router';
import { ApiError } from '../api/client';
import { useCourse, useCourseChange } from '../api/courses';
import type { Course, Wave } from '../api/types';
import {
  Button,
  Card,
  Checkbox,
  Input,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  ProgressBar,
  SectionTitle,
  Segmented,
  Tag,
  TextLink,
  TopicChip,
} from '../components/ui';
import { activeWaveText, cellState } from '../lib/courses';

const WAVES: { value: Wave; label: string }[] = [
  { value: 'passive', label: 'New lessons' },
  { value: 'active', label: 'Active wave' },
];

function TodayCard({ c, change }: { c: Course; change: ReturnType<typeof useCourseChange> }) {
  const tick = (lesson: number, wave: Wave) => change.mutate({ kind: 'tick', lesson, wave });
  return (
    <Card>
      <p className="text-muted font-mono text-label">today</p>
      {c.today ? (
        <div className="mt-2 space-y-3">
          {c.today.passive && (
            <div className="flex flex-wrap items-center justify-between gap-2">
              <p>
                <span className="font-semibold">Lesson {c.today.passive}</span>
                <span className="text-muted text-secondary">
                  {' '}
                  · listen, read along, repeat aloud · {c.minutes_per_lesson} min
                </span>
              </p>
              <Button
                variant="primary"
                disabled={change.isPending}
                onClick={() => tick(c.today!.passive!, 'passive')}
              >
                Done
              </Button>
            </div>
          )}
          {c.today.active && (
            <div className="flex flex-wrap items-center justify-between gap-2">
              <p>
                <span className="font-semibold">Active review: lesson {c.today.active}</span>
                <span className="text-muted text-secondary">
                  {' '}
                  · cover the Spanish, translate back · {c.active_minutes} min
                </span>
              </p>
              <Button disabled={change.isPending} onClick={() => tick(c.today!.active!, 'active')}>
                Done
              </Button>
            </div>
          )}
        </div>
      ) : (
        <p className="mt-2">
          {c.next_passive === null && c.next_active === null
            ? 'Course finished. ¡Enhorabuena!'
            : 'Today’s lesson is done. One a day is the method; see you tomorrow.'}
        </p>
      )}
      {c.ticked_today && c.next_active !== null && !c.today && (
        <div className="mt-3 flex flex-wrap items-center justify-between gap-2">
          <p className="text-secondary">Active review still open: lesson {c.next_active}</p>
          <Button disabled={change.isPending} onClick={() => tick(c.next_active!, 'active')}>
            Done
          </Button>
        </div>
      )}
      <Checkbox
        className="text-secondary mt-3"
        label="Show this course on the Today screen"
        checked={c.on_today}
        disabled={change.isPending}
        onChange={(e) => change.mutate({ kind: 'today', on: e.target.checked })}
      />
    </Card>
  );
}

function Grid({ c, change }: { c: Course; change: ReturnType<typeof useCourseChange> }) {
  const [wave, setWave] = useState<Wave>('passive');
  const waves = c.active_wave_from === null ? WAVES.slice(0, 1) : WAVES;
  const numbers = Array.from({ length: c.lessons }, (_, i) => i + 1);
  return (
    <>
      {waves.length > 1 && (
        <Segmented label="Which wave" options={waves} value={wave} onChange={setWave} />
      )}
      <p className="text-muted text-secondary mt-3">
        {wave === 'passive' ? 'Tap a lesson to tick or untick it.' : activeWaveText(c)}
      </p>
      <div className="mt-3 flex flex-wrap gap-1" role="group" aria-label={`${wave} lessons`}>
        {numbers.map((n) => {
          const st = cellState(c, wave, n);
          const done = st === 'done';
          return (
            <Button
              key={n}
              square
              variant={done ? 'primary' : 'secondary'}
              aria-pressed={done}
              aria-label={`Lesson ${n}${st === 'next' ? ', next' : ''}`}
              title={st === 'locked' ? 'The active wave hasn’t reached this lesson yet' : undefined}
              disabled={change.isPending || st === 'locked'}
              className={`font-mono ${st === 'next' ? 'underline underline-offset-4' : ''}`}
              onClick={() => change.mutate({ kind: done ? 'untick' : 'tick', lesson: n, wave })}
            >
              {n}
            </Button>
          );
        })}
      </div>
    </>
  );
}

function MarkThrough({ c, change }: { c: Course; change: ReturnType<typeof useCourseChange> }) {
  const [through, setThrough] = useState('');
  const n = Number.parseInt(through, 10);
  const valid = Number.isInteger(n) && n >= 1 && n <= c.lessons;
  return (
    <form
      className="flex flex-wrap items-end gap-2"
      onSubmit={(e) => {
        e.preventDefault();
        if (valid)
          change.mutate({ kind: 'through', through: n }, { onSuccess: () => setThrough('') });
      }}
    >
      <label className="flex flex-col gap-1">
        <span className="text-secondary">Already done lessons 1 to</span>
        <Input
          type="number"
          inputMode="numeric"
          min={1}
          max={c.lessons}
          className="w-28"
          value={through}
          onChange={(e) => setThrough(e.target.value)}
        />
      </label>
      <Button type="submit" disabled={!valid || change.isPending}>
        Mark them done
      </Button>
    </form>
  );
}

/** An outside course you study from its own book and audio; Kindling only keeps your place. */
export default function CoursePage() {
  const { id = '' } = useParams();
  const course = useCourse(id);
  const change = useCourseChange(id);

  if (course.error) {
    const missing = course.error instanceof ApiError && [404, 422].includes(course.error.status);
    return (
      <Page width="narrow">
        <TextLink to="/settings">← Settings</TextLink>
        <Notice tone="danger">{missing ? 'No such course.' : 'Couldn’t load the course.'}</Notice>
      </Page>
    );
  }
  if (!course.data)
    return (
      <Page width="narrow">
        <PageSkeleton />
      </Page>
    );
  const c = course.data;

  return (
    <Page width="narrow">
      <PageHeader
        eyebrow={`${c.publisher} · outside course`}
        title={c.title}
        description="You study from the book and audio. Kindling keeps your place, schedules the two waves and logs your time."
      />
      {c.status === 'unverified' && (
        <Notice tone="muted" className="mb-4">
          Edition details are unconfirmed: check that your copy has {c.lessons} lessons. {c.notes}
        </Notice>
      )}
      <TodayCard c={c} change={change} />
      {change.isError && (
        <Notice tone="danger" className="mt-2">
          That didn’t save. Try again.
        </Notice>
      )}

      <Card className="mt-4">
        <div className="flex justify-between font-mono text-label">
          <span>new lessons</span>
          <span>
            {c.passive_done}/{c.lessons}
          </span>
        </div>
        <div className="mt-2">
          <ProgressBar
            value={c.passive_done / c.lessons}
            label={`${c.passive_done} of ${c.lessons} lessons done`}
          />
        </div>
        {c.active_wave_from !== null && (
          <>
            <div className="mt-4 flex justify-between font-mono text-label">
              <span>active wave</span>
              <span>
                {c.active_done}/{c.lessons}
              </span>
            </div>
            <div className="mt-2">
              <ProgressBar
                value={c.active_done / c.lessons}
                label={`${c.active_done} of ${c.lessons} active lessons done`}
              />
            </div>
          </>
        )}
      </Card>

      <section className="mt-8">
        <SectionTitle>How the method works</SectionTitle>
        <Card>
          <ol className="list-decimal space-y-2 pl-6">
            <li>
              <span className="font-semibold">Passive wave, every day:</span> listen to the new
              lesson&apos;s dialogue, read it with the translation and notes, then repeat it aloud.
              Don&apos;t drill or memorize; just absorb it.
            </li>
            {c.active_wave_from !== null && (
              <li>
                <span className="font-semibold">
                  Active wave, from lesson {c.active_wave_from}:
                </span>{' '}
                also take an early lesson (starting at 1), cover the Spanish, and translate the
                English back into Spanish out loud and in writing. Then check. It stays{' '}
                {c.active_wave_from - 1} lessons behind your new lesson.
              </li>
            )}
            <li>
              Put phrases you want to keep in <TextLink to="/phrases">your phrase cards</TextLink>{' '}
              (type them yourself) and Kindling will bring them back for review.
            </li>
          </ol>
        </Card>
      </section>

      <section className="mt-8">
        <SectionTitle>Lessons</SectionTitle>
        <Card>
          <Grid c={c} change={change} />
          <div className="border-border mt-6 border-t pt-4">
            <MarkThrough c={c} change={change} />
          </div>
        </Card>
      </section>

      <section className="mt-8">
        <SectionTitle>Goes with</SectionTitle>
        <div className="flex flex-wrap gap-2">
          {c.topics.map((t) => (
            <TopicChip key={t.id} id={t.id} label={t.title} />
          ))}
        </div>
        <p className="text-muted text-secondary mt-4">
          Time is logged to <Tag tone="muted">{c.main_topic.title}</Tag>. Checked {c.verified_on}.
          Sources:{' '}
          {c.sources.map((s, i) => (
            <span key={s}>
              {i > 0 && ', '}
              <a href={s} target="_blank" rel="noreferrer noopener" className="break-all">
                {new URL(s).hostname}
              </a>
            </span>
          ))}
        </p>
      </section>
    </Page>
  );
}
