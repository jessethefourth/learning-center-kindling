import { useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { Link } from 'react-router';
import { useDomains } from '../api/kb';
import {
  answerWalk,
  cancelWalk,
  finishWalk,
  startWalk,
  usePlacementFields,
  useWalk,
} from '../api/learn';
import type { AnswerValue, WalkAnswerResult } from '../api/types';
import QuestionInput, { formatAnswer } from '../components/QuestionInput';
import { STATE_LABELS } from '../lib/mastery';

/** The in-app adaptive skill check, for fields that have quiz questions. */
export default function PlacementCheckPage() {
  const qc = useQueryClient();
  const fields = usePlacementFields();
  const domains = useDomains();
  const walk = useWalk();
  const [chosen, setChosen] = useState<Set<string>>(new Set());
  const [given, setGiven] = useState<AnswerValue | undefined>();
  const [last, setLast] = useState<WalkAnswerResult | null>(null);
  const [saved, setSaved] = useState<number | null>(null);
  const [error, setError] = useState(false);

  const refresh = (data?: unknown) => {
    if (data) qc.setQueryData(['walk'], data);
    else void qc.invalidateQueries({ queryKey: ['walk'] });
  };
  const run = async (fn: () => Promise<unknown>) => {
    try {
      setError(false);
      await fn();
    } catch {
      setError(true);
    }
  };

  if (!walk.data || !fields.data) return <p className="p-6">Loading…</p>;
  const w = walk.data;
  const title = (f: string) => domains.data?.find((d) => d.id === f)?.title ?? f;

  return (
    <article className="mx-auto max-w-2xl p-6">
      <h1 className="text-2xl font-bold">Placement check</h1>
      <p className="mt-1 text-sm text-neutral-500">
        Short and adaptive: a right answer moves you to harder topics, a miss to easier ones. Only
        fields with quiz questions can be checked so far.
      </p>

      {saved !== null && (
        <p className="mt-4 text-green-700 dark:text-green-400">
          Saved {saved} topics. See them on the{' '}
          <Link className="underline" to="/progress">
            Progress
          </Link>{' '}
          page.
        </p>
      )}

      {!w.active && (
        <section className="mt-4">
          <p className="text-sm font-medium">Which fields?</p>
          <ul className="mt-2 space-y-1">
            {Object.entries(fields.data).map(([f, n]) => (
              <li key={f}>
                <label className="flex items-center gap-2 text-sm">
                  <input
                    type="checkbox"
                    checked={chosen.has(f)}
                    onChange={(e) => {
                      const next = new Set(chosen);
                      if (e.target.checked) next.add(f);
                      else next.delete(f);
                      setChosen(next);
                    }}
                  />
                  {title(f)} <span className="text-neutral-500">({n} topics)</span>
                </label>
              </li>
            ))}
          </ul>
          <button
            disabled={chosen.size === 0}
            onClick={() =>
              run(async () => {
                setSaved(null);
                refresh(await startWalk([...chosen]));
              })
            }
            className="mt-3 rounded bg-neutral-900 px-3 py-1 text-sm text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
          >
            Start
          </button>
        </section>
      )}

      {last && (
        <div className="mt-4 rounded bg-neutral-100 p-3 text-sm dark:bg-neutral-900">
          <p className={last.correct ? 'text-green-700 dark:text-green-400' : 'text-red-600'}>
            {last.correct ? 'Correct.' : `Answer: ${formatAnswer(last.answer)}`}
          </p>
          <p className="text-neutral-600 dark:text-neutral-400">{last.explanation}</p>
        </div>
      )}

      {w.active && !w.done && w.question && (
        <section className="mt-4 rounded border border-neutral-200 p-4 dark:border-neutral-800">
          <p className="text-xs text-neutral-500">
            Question {w.answered + 1} · {title(w.field ?? '')} · {w.topic_title}
          </p>
          <p className="mt-2 font-medium">{w.question.prompt}</p>
          <div className="mt-3">
            <QuestionInput question={w.question} value={given} onChange={setGiven} />
          </div>
          <div className="mt-4 flex gap-3">
            <button
              disabled={given === undefined}
              onClick={() =>
                run(async () => {
                  const r = await answerWalk(w.question!.id, given!);
                  setLast(r);
                  setGiven(undefined);
                  refresh(r.next);
                })
              }
              className="rounded bg-neutral-900 px-3 py-1 text-sm text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
            >
              Answer
            </button>
            <button
              className="text-sm underline"
              onClick={() =>
                run(async () => {
                  await cancelWalk();
                  setLast(null);
                  refresh();
                })
              }
            >
              Cancel
            </button>
          </div>
        </section>
      )}

      {w.active && w.done && (
        <section className="mt-4">
          <p className="font-medium">Done. Here&apos;s what will be saved:</p>
          <ul className="mt-2 text-sm">
            {Object.entries(w.results).map(([t, s]) => (
              <li key={t}>
                <Link className="underline" to={`/topics/${encodeURIComponent(t)}`}>
                  {t}
                </Link>
                : {STATE_LABELS[s]}
              </li>
            ))}
          </ul>
          <p className="mt-2 text-xs text-neutral-500">
            Topics you set by hand are kept as they are.
          </p>
          <div className="mt-3 flex gap-3">
            <button
              onClick={() =>
                run(async () => {
                  const r = await finishWalk();
                  setSaved(r.saved);
                  setLast(null);
                  refresh();
                  void qc.invalidateQueries({ queryKey: ['progress'] });
                })
              }
              className="rounded bg-neutral-900 px-3 py-1 text-sm text-white dark:bg-white dark:text-neutral-900"
            >
              Save results
            </button>
            <button
              className="text-sm underline"
              onClick={() =>
                run(async () => {
                  await cancelWalk();
                  setLast(null);
                  refresh();
                })
              }
            >
              Discard
            </button>
          </div>
        </section>
      )}
      {error && <p className="mt-3 text-sm text-red-600">Something went wrong. Try again.</p>}
    </article>
  );
}
