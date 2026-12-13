import { useState } from 'react';
import { useLogActivity, useSetState, useTopicProgress } from '../api/progress';
import type { ManualState } from '../api/types';
import { STATE_LABELS, sourceLabel } from '../lib/mastery';
import { MasteryDot } from './MasteryLegend';
import { Button, Input, Notice, Panel, Select, Skeleton } from './ui';

const MANUAL_STATES: ManualState[] = ['unknown', 'learning', 'practiced', 'mastered'];

function when(iso: string): string {
  return new Date(iso).toLocaleString(undefined, { dateStyle: 'medium', timeStyle: 'short' });
}

/** The topic page's progress box: current state, a way to change it, and a session log. */
export default function ProgressPanel({ topicId, color }: { topicId: string; color: string }) {
  const progress = useTopicProgress(topicId);
  const setState = useSetState(topicId);
  const logActivity = useLogActivity();
  const [minutes, setMinutes] = useState(30);
  const [rating, setRating] = useState<number | ''>('');
  const [note, setNote] = useState('');

  if (progress.error) return <Notice tone="danger">Couldn’t load your progress.</Notice>;
  if (!progress.data) return <Skeleton className="h-64 w-full" />;
  const { mastery, activity } = progress.data;

  const submit = (e: React.FormEvent) => {
    e.preventDefault();
    logActivity.mutate(
      {
        topic_id: topicId,
        minutes,
        ...(rating === '' ? {} : { rating }),
        ...(note.trim() ? { note: note.trim() } : {}),
      },
      { onSuccess: () => setNote('') },
    );
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2">
        <MasteryDot state={mastery.state} color={color} />
        <span className="font-semibold">{STATE_LABELS[mastery.state]}</span>
        <span className="text-muted text-secondary">· {sourceLabel(mastery.source)}</span>
      </div>
      {mastery.state === 'tested_out' && (
        <p className="text-muted text-label">
          Based on one placement question, so it&apos;s likely, not certain. A short quiz will
          confirm it before an exam depends on it.
        </p>
      )}

      <label className="text-secondary flex flex-wrap items-center gap-2">
        Change it:
        <Select
          value=""
          disabled={setState.isPending}
          onChange={(e) => e.target.value && setState.mutate(e.target.value as ManualState)}
        >
          <option value="">Choose…</option>
          {MANUAL_STATES.filter((s) => s !== mastery.state).map((s) => (
            <option key={s} value={s}>
              {STATE_LABELS[s]}
            </option>
          ))}
        </Select>
        {setState.isError && <Notice tone="danger">Couldn’t save.</Notice>}
      </label>

      <Panel>
        <form onSubmit={submit} className="space-y-3">
          <p className="font-semibold">Log a study session</p>
          <div className="text-secondary flex flex-wrap gap-4">
            <label className="flex items-center gap-2">
              Minutes
              <Input
                type="number"
                min={1}
                max={600}
                required
                className="w-24 font-mono"
                value={minutes}
                onChange={(e) => setMinutes(Number(e.target.value))}
              />
            </label>
            <label className="flex items-center gap-2">
              How did it go?
              <Select
                value={rating}
                onChange={(e) => setRating(e.target.value === '' ? '' : Number(e.target.value))}
              >
                <option value="">(skip)</option>
                <option value={1}>1 · rough</option>
                <option value={2}>2</option>
                <option value={3}>3 · okay</option>
                <option value={4}>4</option>
                <option value={5}>5 · great</option>
              </Select>
            </label>
          </div>
          <Input
            type="text"
            maxLength={500}
            placeholder="Note (optional)"
            aria-label="Note"
            className="w-full"
            value={note}
            onChange={(e) => setNote(e.target.value)}
          />
          <div className="flex items-center gap-2">
            <Button type="submit" variant="primary" disabled={logActivity.isPending}>
              Save session
            </Button>
            {logActivity.isError && <Notice tone="danger">Couldn’t save.</Notice>}
            {logActivity.isSuccess && <Notice tone="success">Saved.</Notice>}
          </div>
        </form>
      </Panel>

      <div>
        <p className="mb-2 font-semibold">Recent activity</p>
        {activity.length === 0 ? (
          <p className="text-muted text-secondary">Nothing yet.</p>
        ) : (
          <ul className="text-secondary space-y-1">
            {activity.map((a) => (
              <li key={a.id} className="flex flex-wrap gap-x-2">
                <span className="text-muted font-mono text-label">{when(a.created_at)}</span>
                <span>{a.kind}</span>
                {a.minutes != null && <span className="font-mono">· {a.minutes}m</span>}
                {a.rating != null && <span>· rated {a.rating}/5</span>}
                {/* Notes are shown as plain text; React escapes them, so they can't inject HTML. */}
                {a.note && <span className="text-muted">· {a.note}</span>}
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
