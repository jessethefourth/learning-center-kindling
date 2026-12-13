import { useState } from 'react';
import { useQuiz, useSubmitQuiz } from '../api/learn';
import type { AnswerValue } from '../api/types';
import { isSpanishTopic } from '../lib/accents';
import QuestionInput, { formatAnswer } from './QuestionInput';
import { Button, Card, Checkbox, Notice, Panel, Skeleton, Tag } from './ui';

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

  if (quiz.error) return <Notice tone="danger">Couldn’t load the quiz.</Notice>;
  if (!quiz.data) return <Skeleton className="h-40 w-full" />;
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
        <Checkbox
          checked={testOut}
          onChange={(e) => setTestOut(e.target.checked)}
          label={`Test out: ${Math.round(quiz.data.pass_mark * 100)}% or more marks this topic as tested out`}
        />
      )}
      <ol className="space-y-4">
        {quiz.data.questions.map((q, i) => {
          const r = byId.get(q.id);
          return (
            <Card
              as="li"
              key={q.id}
              className={r ? (r.correct ? 'border-accent' : 'border-danger') : ''}
            >
              {q.objective && (
                <p className="mb-1">
                  <Tag title={q.objective.title}>{q.objective.label}</Tag>
                </p>
              )}
              <p className="mb-2 font-semibold">
                <span className="text-accent font-mono">{String(i + 1).padStart(2, '0')}</span>{' '}
                {q.prompt}
              </p>
              <QuestionInput
                question={q}
                value={answers[q.id]}
                onChange={(v) => setAnswers({ ...answers, [q.id]: v })}
                disabled={!!result}
                accents={isSpanishTopic(quizId)}
              />
              {!result && (
                <Checkbox
                  className="text-muted text-secondary mt-2"
                  checked={flagged.has(q.id)}
                  onChange={(e) => {
                    const next = new Set(flagged);
                    if (e.target.checked) next.add(q.id);
                    else next.delete(q.id);
                    setFlagged(next);
                  }}
                  label="Flag for review (even if I get it right)"
                />
              )}
              {r && (
                <div className="mt-3 space-y-1">
                  <Notice tone={r.correct ? 'success' : 'danger'}>
                    {r.correct ? 'Correct' : `Answer: ${formatAnswer(r.answer)}`}
                  </Notice>
                  <p className="text-muted text-secondary">{r.explanation}</p>
                </div>
              )}
            </Card>
          );
        })}
      </ol>
      {result ? (
        <Panel raised className="space-y-1">
          <p className="font-semibold">
            <span className="font-mono">
              {result.correct}/{result.total} · {Math.round(result.score * 100)}%
            </span>
            {result.tested_out && ' · Tested out!'}
          </p>
          {result.new_review_cards > 0 && (
            <p className="text-secondary">
              {result.new_review_cards} new review card{result.new_review_cards > 1 ? 's' : ''} for
              later.
            </p>
          )}
          <div className="pt-2">
            <Button onClick={restart}>Try again</Button>
          </div>
        </Panel>
      ) : (
        <Button type="submit" variant="primary" disabled={submit.isPending}>
          Check answers
        </Button>
      )}
      {submit.isError && <Notice tone="danger">Couldn’t submit.</Notice>}
    </form>
  );
}
