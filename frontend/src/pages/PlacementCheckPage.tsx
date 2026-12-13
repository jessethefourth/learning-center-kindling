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
import {
  Button,
  Card,
  Checkbox,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  Panel,
  SectionTitle,
} from '../components/ui';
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

  if (!walk.data || !fields.data)
    return (
      <Page width="narrow">
        <PageHeader title="Placement check" />
        <PageSkeleton rows={2} />
      </Page>
    );
  const w = walk.data;
  const title = (f: string) => domains.data?.find((d) => d.id === f)?.title ?? f;

  const cancel = () =>
    run(async () => {
      await cancelWalk();
      setLast(null);
      refresh();
    });

  return (
    <Page width="narrow">
      <PageHeader
        title="Placement check"
        description="Short and adaptive: a right answer moves you to harder topics, a miss to easier ones. Only fields with quiz questions can be checked so far."
      />

      {saved !== null && (
        <Notice tone="success" className="mb-4">
          Saved {saved} topics. See them on the <Link to="/progress">Progress</Link> page.
        </Notice>
      )}

      {!w.active && (
        <Card>
          <SectionTitle>Which fields?</SectionTitle>
          <ul>
            {Object.entries(fields.data).map(([f, n]) => (
              <li key={f}>
                <Checkbox
                  checked={chosen.has(f)}
                  onChange={(e) => {
                    const next = new Set(chosen);
                    if (e.target.checked) next.add(f);
                    else next.delete(f);
                    setChosen(next);
                  }}
                  label={
                    <>
                      {title(f)} <span className="text-muted font-mono text-label">{n} topics</span>
                    </>
                  }
                />
              </li>
            ))}
          </ul>
          <div className="mt-3">
            <Button
              variant="primary"
              disabled={chosen.size === 0}
              onClick={() =>
                run(async () => {
                  setSaved(null);
                  refresh(await startWalk([...chosen]));
                })
              }
            >
              Start
            </Button>
          </div>
        </Card>
      )}

      {last && (
        <Panel raised className="mb-4 space-y-1">
          <Notice tone={last.correct ? 'success' : 'danger'}>
            {last.correct ? 'Correct.' : `Answer: ${formatAnswer(last.answer)}`}
          </Notice>
          <p className="text-muted text-secondary">{last.explanation}</p>
        </Panel>
      )}

      {w.active && !w.done && w.question && (
        <Card>
          <p className="text-muted font-mono text-label">
            question {w.answered + 1} · {w.field} · {w.topic_id}
          </p>
          <p className="mt-2 font-semibold">{w.question.prompt}</p>
          <div className="mt-3">
            <QuestionInput question={w.question} value={given} onChange={setGiven} />
          </div>
          <div className="mt-4 flex flex-wrap gap-2">
            <Button
              variant="primary"
              disabled={given === undefined}
              onClick={() =>
                run(async () => {
                  const r = await answerWalk(w.question!.id, given!);
                  setLast(r);
                  setGiven(undefined);
                  refresh(r.next);
                })
              }
            >
              Answer
            </Button>
            <Button onClick={cancel}>Cancel</Button>
          </div>
        </Card>
      )}

      {w.active && w.done && (
        <Card>
          <SectionTitle>Done. Here&apos;s what will be saved:</SectionTitle>
          <ul className="text-secondary space-y-1">
            {Object.entries(w.results).map(([t, s]) => (
              <li key={t}>
                <Link className="font-mono" to={`/topics/${encodeURIComponent(t)}`}>
                  {t}
                </Link>
                : {STATE_LABELS[s]}
              </li>
            ))}
          </ul>
          <p className="text-muted text-secondary mt-2">
            Topics you set by hand are kept as they are.
          </p>
          <div className="mt-4 flex flex-wrap gap-2">
            <Button
              variant="primary"
              onClick={() =>
                run(async () => {
                  const r = await finishWalk();
                  setSaved(r.saved);
                  setLast(null);
                  refresh();
                  void qc.invalidateQueries({ queryKey: ['progress'] });
                })
              }
            >
              Save results
            </Button>
            <Button onClick={cancel}>Discard</Button>
          </div>
        </Card>
      )}
      {error && (
        <Notice tone="danger" className="mt-3">
          Something went wrong. Try again.
        </Notice>
      )}
    </Page>
  );
}
