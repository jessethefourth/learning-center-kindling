import { useQueryClient } from '@tanstack/react-query';
import { useRef, useState } from 'react';
import { gradePhrase, useDuePhrases } from '../api/phrases';
import type { Grade } from '../api/types';
import { GRADES, sameAnswer } from '../lib/grades';
import AccentBar from './AccentBar';
import { Button, ButtonLink, Card, EmptyState, Input, Notice, PageSkeleton, Tag } from './ui';

/** Review your own phrase cards: see the cue, say or type the Spanish, check, then grade. */
export default function PhraseReviews() {
  const due = useDuePhrases();
  const qc = useQueryClient();
  const [index, setIndex] = useState(0);
  const [typed, setTyped] = useState('');
  const [shown, setShown] = useState(false);
  const [busy, setBusy] = useState(false);
  const [done, setDone] = useState(0);
  const [error, setError] = useState(false);
  const box = useRef<HTMLInputElement>(null);

  if (due.error) return <Notice tone="danger">Couldn’t load your phrases.</Notice>;
  if (!due.data) return <PageSkeleton rows={1} />;
  const card = due.data[index];

  if (!card)
    return (
      <EmptyState
        title={done > 0 ? `All done: ${done} reviewed.` : 'No phrases due right now.'}
        action={
          <div className="flex flex-wrap justify-center gap-2">
            <ButtonLink to="/phrases">Add or edit phrases</ButtonLink>
            {done > 0 && (
              <Button
                onClick={() => {
                  setIndex(0);
                  setDone(0);
                  void qc.invalidateQueries({ queryKey: ['phrases'] });
                }}
              >
                Check for more
              </Button>
            )}
          </div>
        }
      >
        Phrases you type in come back here, spaced out over days and weeks.
      </EmptyState>
    );

  const grade = async (g: Grade) => {
    setBusy(true);
    try {
      await gradePhrase(card.id, g);
      setDone(done + 1);
      setIndex(index + 1);
      setTyped('');
      setShown(false);
      setError(false);
      void qc.invalidateQueries({ queryKey: ['progress', 'today'] });
    } catch {
      setError(true);
    } finally {
      setBusy(false);
    }
  };

  return (
    <>
      <p className="text-muted mb-2 font-mono text-label">
        {index + 1} of {due.data.length} due
      </p>
      <Card>
        {card.source && <Tag tone="muted">{card.source}</Tag>}
        <p className="mt-2 font-semibold">{card.front}</p>
        <form
          className="mt-3"
          onSubmit={(e) => {
            e.preventDefault();
            setShown(true);
          }}
        >
          <Input
            ref={box}
            lang="es"
            maxLength={200}
            className="w-full"
            disabled={shown}
            placeholder="Type it, or just say it aloud"
            aria-label="Your Spanish"
            value={typed}
            onChange={(e) => setTyped(e.target.value)}
          />
          <AccentBar target={box} value={typed} onChange={setTyped} disabled={shown} />
          {!shown && (
            <div className="mt-4">
              <Button type="submit" variant="primary">
                Show answer
              </Button>
            </div>
          )}
        </form>
        {shown && (
          <div className="mt-4 space-y-1">
            {typed.trim() !== '' && (
              <Notice tone={sameAnswer(typed, card.back) ? 'success' : 'muted'}>
                {sameAnswer(typed, card.back) ? 'Exactly right.' : 'Compare yours with the answer.'}
              </Notice>
            )}
            <p lang="es" className="text-secondary">
              <span className="font-semibold">Answer:</span> {card.back}
            </p>
            {card.note && <p className="text-muted text-secondary">{card.note}</p>}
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
    </>
  );
}
