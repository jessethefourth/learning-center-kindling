import { useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { Link } from 'react-router';
import { gradeCard, revealCard, useDueReviews } from '../api/learn';
import type { AnswerValue, CardAnswer, Grade } from '../api/types';
import QuestionInput, { formatAnswer } from '../components/QuestionInput';

const GRADES: { grade: Grade; label: string; help: string }[] = [
  { grade: 'again', label: 'Again', help: 'Didn’t know it' },
  { grade: 'hard', label: 'Hard', help: 'Got it, with effort' },
  { grade: 'good', label: 'Good', help: 'Got it' },
  { grade: 'easy', label: 'Easy', help: 'Too easy' },
];

export default function ReviewsPage() {
  const due = useDueReviews();
  const qc = useQueryClient();
  const [index, setIndex] = useState(0);
  const [given, setGiven] = useState<AnswerValue | undefined>();
  const [revealed, setRevealed] = useState<CardAnswer | null>(null);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(0);
  const [error, setError] = useState(false);

  if (due.error) return <p className="p-6 text-red-600">Couldn&apos;t load reviews.</p>;
  if (!due.data) return <p className="p-6">Loading…</p>;
  const card = due.data[index];

  const reveal = async () => {
    setBusy(true);
    try {
      setRevealed(await revealCard(card.id, given ?? null));
      setError(false);
    } catch {
      setError(true);
    } finally {
      setBusy(false);
    }
  };

  const grade = async (g: Grade) => {
    setBusy(true);
    try {
      await gradeCard(card.id, g);
      setDone(done + 1);
      setIndex(index + 1);
      setGiven(undefined);
      setRevealed(null);
      setError(false);
      void qc.invalidateQueries({ queryKey: ['progress'] });
    } catch {
      setError(true);
    } finally {
      setBusy(false);
    }
  };

  return (
    <article className="mx-auto max-w-2xl p-6">
      <h1 className="text-2xl font-bold">Reviews</h1>
      {!card ? (
        <div className="mt-4">
          <p>{done > 0 ? `All done: ${done} reviewed. 🎉` : 'Nothing due right now.'}</p>
          <p className="mt-1 text-sm text-neutral-500">
            Questions you miss or flag in quizzes come back here, spaced out over days and weeks.
          </p>
          <Link className="mt-2 inline-block underline" to="/">
            Back to Today
          </Link>
          {done > 0 && (
            <button
              className="ml-4 underline"
              onClick={() => {
                setIndex(0);
                setDone(0);
                void qc.invalidateQueries({ queryKey: ['reviews'] });
              }}
            >
              Check for more
            </button>
          )}
        </div>
      ) : (
        <section className="mt-4 rounded border border-neutral-200 p-4 dark:border-neutral-800">
          <p className="text-xs text-neutral-500">
            {index + 1} of {due.data.length} ·{' '}
            <Link className="underline" to={`/topics/${encodeURIComponent(card.topic_id)}`}>
              {card.topic_title}
            </Link>
          </p>
          <p className="mt-2 font-medium">{card.question.prompt}</p>
          <div className="mt-3">
            <QuestionInput
              question={card.question}
              value={given}
              onChange={setGiven}
              disabled={!!revealed}
            />
          </div>
          {!revealed ? (
            <button
              disabled={busy}
              onClick={reveal}
              className="mt-4 rounded bg-neutral-900 px-3 py-1 text-sm text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
            >
              Show answer
            </button>
          ) : (
            <div className="mt-4">
              {revealed.correct !== null && (
                <p
                  className={
                    revealed.correct ? 'text-green-700 dark:text-green-400' : 'text-red-600'
                  }
                >
                  {revealed.correct ? 'You got it.' : 'Not quite.'}
                </p>
              )}
              <p className="text-sm">
                <span className="font-medium">Answer:</span> {formatAnswer(revealed.answer)}
              </p>
              <p className="text-sm text-neutral-600 dark:text-neutral-400">
                {revealed.explanation}
              </p>
              <p className="mt-4 text-sm">How did that go?</p>
              <div className="mt-2 flex flex-wrap gap-2">
                {GRADES.map((g) => (
                  <button
                    key={g.grade}
                    disabled={busy}
                    onClick={() => grade(g.grade)}
                    className="rounded border border-neutral-300 px-3 py-1 text-sm hover:bg-neutral-200 disabled:opacity-50 dark:border-neutral-700 dark:hover:bg-neutral-800"
                    title={g.help}
                  >
                    {g.label}
                  </button>
                ))}
              </div>
            </div>
          )}
          {error && <p className="mt-2 text-sm text-red-600">Something went wrong. Try again.</p>}
        </section>
      )}
    </article>
  );
}
