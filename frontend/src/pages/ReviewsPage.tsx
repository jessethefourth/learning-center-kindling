import { useQueryClient } from '@tanstack/react-query';
import { useState } from 'react';
import { Link, useSearchParams } from 'react-router';
import { gradeCard, revealCard, useDueReviews } from '../api/learn';
import { useDuePhrases } from '../api/phrases';
import type { AnswerValue, CardAnswer, Grade } from '../api/types';
import PhraseReviews from '../components/PhraseReviews';
import { GRADES } from '../lib/grades';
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
  Segmented,
} from '../components/ui';

function QuizReviews() {
  const due = useDueReviews();
  const qc = useQueryClient();
  const [index, setIndex] = useState(0);
  const [given, setGiven] = useState<AnswerValue | undefined>();
  const [revealed, setRevealed] = useState<CardAnswer | null>(null);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(0);
  const [error, setError] = useState(false);

  if (due.error) return <Notice tone="danger">Couldn&apos;t load reviews.</Notice>;
  if (!due.data) return <PageSkeleton rows={1} />;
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
    <>
      {card && (
        <p className="text-muted mb-2 font-mono text-label">
          {index + 1} of {due.data.length} due
        </p>
      )}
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
    </>
  );
}

type Tab = 'quiz' | 'phrases';

/** Two kinds of review: quiz questions you missed or flagged, and your own phrase cards. */
export default function ReviewsPage() {
  const [params, setParams] = useSearchParams();
  const tab: Tab = params.get('tab') === 'phrases' ? 'phrases' : 'quiz';
  const quiz = useDueReviews();
  const phrases = useDuePhrases();
  const count = (n: number | undefined) => (n ? ` (${n})` : '');
  return (
    <Page width="narrow">
      <PageHeader title="Reviews" />
      <div className="mb-4">
        <Segmented
          label="Which reviews"
          options={[
            { value: 'quiz', label: `Quiz cards${count(quiz.data?.length)}` },
            { value: 'phrases', label: `Your phrases${count(phrases.data?.length)}` },
          ]}
          value={tab}
          onChange={(t) => setParams(t === 'phrases' ? { tab: 'phrases' } : {}, { replace: true })}
        />
      </div>
      {tab === 'phrases' ? <PhraseReviews /> : <QuizReviews />}
    </Page>
  );
}
