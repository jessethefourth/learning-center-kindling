import { useState } from 'react';
import { useQuiz, useSubmitQuiz } from '../api/learn';
import type { AnswerValue } from '../api/types';
import QuestionInput, { formatAnswer } from './QuestionInput';

/**
 * Runs a quiz. In "test out" mode, 80% or more marks the topic tested out.
 * Answers are checked on the server; missed and flagged questions become review cards.
 */
export default function QuizRunner({
  quizId,
  allowTestOut,
}: {
  quizId: string;
  allowTestOut: boolean;
}) {
  const quiz = useQuiz(quizId);
  const submit = useSubmitQuiz(quizId);
  const [answers, setAnswers] = useState<Record<string, AnswerValue>>({});
  const [flagged, setFlagged] = useState<Set<string>>(new Set());
  const [testOut, setTestOut] = useState(false);

  if (quiz.error) return <p className="text-sm text-red-600">Couldn’t load the quiz.</p>;
  if (!quiz.data) return <p className="text-sm">Loading quiz…</p>;
  const result = submit.data;
  const byId = new Map(result?.results.map((r) => [r.id, r]));

  const restart = () => {
    setAnswers({});
    setFlagged(new Set());
    submit.reset();
  };

  return (
    <form
      className="space-y-4"
      onSubmit={(e) => {
        e.preventDefault();
        submit.mutate({ answers, flagged: [...flagged], test_out: testOut });
      }}
    >
      {allowTestOut && !result && (
        <label className="flex items-center gap-2 text-sm">
          <input type="checkbox" checked={testOut} onChange={(e) => setTestOut(e.target.checked)} />
          Test out: {Math.round(quiz.data.pass_mark * 100)}% or more marks this topic as tested out
        </label>
      )}
      <ol className="space-y-4">
        {quiz.data.questions.map((q, i) => {
          const r = byId.get(q.id);
          return (
            <li
              key={q.id}
              className={`rounded border p-3 ${
                r
                  ? r.correct
                    ? 'border-green-500/60'
                    : 'border-red-500/60'
                  : 'border-neutral-200 dark:border-neutral-800'
              }`}
            >
              <p className="mb-2 font-medium">
                {i + 1}. {q.prompt}
              </p>
              <QuestionInput
                question={q}
                value={answers[q.id]}
                onChange={(v) => setAnswers({ ...answers, [q.id]: v })}
                disabled={!!result}
              />
              {!result && (
                <label className="mt-2 flex items-center gap-2 text-xs text-neutral-500">
                  <input
                    type="checkbox"
                    checked={flagged.has(q.id)}
                    onChange={(e) => {
                      const next = new Set(flagged);
                      if (e.target.checked) next.add(q.id);
                      else next.delete(q.id);
                      setFlagged(next);
                    }}
                  />
                  Flag for review (even if I get it right)
                </label>
              )}
              {r && (
                <div className="mt-2 text-sm">
                  <p className={r.correct ? 'text-green-700 dark:text-green-400' : 'text-red-600'}>
                    {r.correct ? 'Correct' : `Answer: ${formatAnswer(r.answer)}`}
                  </p>
                  <p className="text-neutral-600 dark:text-neutral-400">{r.explanation}</p>
                </div>
              )}
            </li>
          );
        })}
      </ol>
      {result ? (
        <div className="rounded bg-neutral-100 p-3 text-sm dark:bg-neutral-900">
          <p className="font-medium">
            {result.correct} of {result.total} ({Math.round(result.score * 100)}%)
            {result.tested_out && ' · Tested out!'}
          </p>
          {result.new_review_cards > 0 && (
            <p>
              {result.new_review_cards} new review card{result.new_review_cards > 1 ? 's' : ''} for
              later.
            </p>
          )}
          <button type="button" className="mt-2 underline" onClick={restart}>
            Try again
          </button>
        </div>
      ) : (
        <button
          type="submit"
          disabled={submit.isPending}
          className="rounded bg-neutral-900 px-3 py-1 text-sm text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
        >
          Check answers
        </button>
      )}
      {submit.isError && <p className="text-sm text-red-600">Couldn’t submit.</p>}
    </form>
  );
}
