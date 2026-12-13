import { useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { Link } from 'react-router';
import { gradeCard, revealCard, useDueReviews } from '../api/learn';
import type { AnswerValue, CardAnswer, Grade } from '../api/types';
import QuestionInput, { formatAnswer } from '../components/QuestionInput';
import {
  Button,
  ButtonLink,
  Card,
  EmptyState,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
} from '../components/ui';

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

  if (due.error)
    return (
      <Page width="narrow">
        <PageHeader title="Reviews" />
        <Notice tone="danger">Couldn&apos;t load reviews.</Notice>
      </Page>
    );
  if (!due.data)
    return (
      <Page width="narrow">
        <PageHeader title="Reviews" />
        <PageSkeleton rows={1} />
      </Page>
    );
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
    <Page width="narrow">
      <PageHeader
        eyebrow={card ? `${index + 1} of ${due.data.length} due` : undefined}
        title="Reviews"
      />
      {!card ? (
        <EmptyState
          title={done > 0 ? `All done: ${done} reviewed.` : 'Nothing due right now.'}
          action={
            <div className="flex flex-wrap justify-center gap-2">
              <ButtonLink to="/">Back to Today</ButtonLink>
              {done > 0 && (
                <Button
                  onClick={() => {
                    setIndex(0);
                    setDone(0);
                    void qc.invalidateQueries({ queryKey: ['reviews'] });
                  }}
                >
                  Check for more
                </Button>
              )}
            </div>
          }
        >
          Questions you miss or flag in quizzes come back here, spaced out over days and weeks.
        </EmptyState>
      ) : (
        <Card>
          <p className="text-muted font-mono text-label">
            <Link to={`/topics/${encodeURIComponent(card.topic_id)}`}>{card.topic_title}</Link>
          </p>
          <p className="mt-2 font-semibold">{card.question.prompt}</p>
          <div className="mt-3">
            <QuestionInput
              question={card.question}
              value={given}
              onChange={setGiven}
              disabled={!!revealed}
            />
          </div>
          {!revealed ? (
            <div className="mt-4">
              <Button variant="primary" disabled={busy} onClick={reveal}>
                Show answer
              </Button>
            </div>
          ) : (
            <div className="mt-4 space-y-1">
              {revealed.correct !== null && (
                <Notice tone={revealed.correct ? 'success' : 'danger'}>
                  {revealed.correct ? 'You got it.' : 'Not quite.'}
                </Notice>
              )}
              <p className="text-secondary">
                <span className="font-semibold">Answer:</span> {formatAnswer(revealed.answer)}
              </p>
              <p className="text-muted text-secondary">{revealed.explanation}</p>
              <p className="pt-3">How did that go?</p>
              <div className="flex flex-wrap gap-2 pt-1">
                {GRADES.map((g) => (
                  <Button
                    key={g.grade}
                    variant={g.grade === 'good' ? 'primary' : 'secondary'}
                    disabled={busy}
                    onClick={() => grade(g.grade)}
                    title={g.help}
                  >
                    {g.label}
                  </Button>
                ))}
              </div>
            </div>
          )}
          {error && (
            <Notice tone="danger" className="mt-2">
              Something went wrong. Try again.
            </Notice>
          )}
        </Card>
      )}
    </Page>
  );
}
