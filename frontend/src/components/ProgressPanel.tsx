import { useState } from 'react';
import { useLogActivity, useSetState, useTopicProgress } from '../api/progress';
import type { ManualState } from '../api/types';
import { STATE_LABELS, sourceLabel } from '../lib/mastery';
import { MasteryDot } from './MasteryLegend';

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

  if (progress.error) return <p className="text-sm text-red-600">Couldn’t load your progress.</p>;
  if (!progress.data) return <p className="text-sm">Loading…</p>;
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

  const input =
    'rounded border border-neutral-300 bg-transparent p-1 text-sm dark:border-neutral-700';

  return (
    <div className="space-y-4">
      <div className="flex items-center gap-2">
        <MasteryDot state={mastery.state} color={color} />
        <span className="font-medium">{STATE_LABELS[mastery.state]}</span>
        <span className="text-sm text-neutral-500">· {sourceLabel(mastery.source)}</span>
      </div>
      {mastery.state === 'tested_out' && (
        <p className="text-xs text-neutral-500">
          Based on one placement question, so it&apos;s likely, not certain. A short quiz will
          confirm it before an exam depends on it.
        </p>
      )}

      <label className="flex flex-wrap items-center gap-2 text-sm">
        Change it:
        <select
          className={input}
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
        </select>
        {setState.isError && <span className="text-red-600">Couldn’t save.</span>}
      </label>

      <form
        onSubmit={submit}
        className="space-y-2 rounded border border-neutral-200 p-3 dark:border-neutral-800"
      >
        <p className="text-sm font-medium">Log a study session</p>
        <div className="flex flex-wrap gap-3 text-sm">
          <label className="flex items-center gap-1">
            Minutes
            <input
              type="number"
              min={1}
              max={600}
              required
              className={`${input} w-20`}
              value={minutes}
              onChange={(e) => setMinutes(Number(e.target.value))}
            />
          </label>
          <label className="flex items-center gap-1">
            How did it go?
            <select
              className={input}
              value={rating}
              onChange={(e) => setRating(e.target.value === '' ? '' : Number(e.target.value))}
            >
              <option value="">(skip)</option>
              <option value={1}>1 · rough</option>
              <option value={2}>2</option>
              <option value={3}>3 · okay</option>
              <option value={4}>4</option>
              <option value={5}>5 · great</option>
            </select>
          </label>
        </div>
        <input
          type="text"
          maxLength={500}
          placeholder="Note (optional)"
          className={`${input} w-full`}
          value={note}
          onChange={(e) => setNote(e.target.value)}
        />
        <div className="flex items-center gap-2">
          <button
            type="submit"
            disabled={logActivity.isPending}
            className="rounded bg-neutral-900 px-3 py-1 text-sm text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
          >
            Save session
          </button>
          {logActivity.isError && <span className="text-sm text-red-600">Couldn’t save.</span>}
          {logActivity.isSuccess && <span className="text-sm text-green-700">Saved.</span>}
        </div>
      </form>

      <div>
        <p className="mb-1 text-sm font-medium">Recent activity</p>
        {activity.length === 0 ? (
          <p className="text-sm text-neutral-500">Nothing yet.</p>
        ) : (
          <ul className="space-y-1 text-sm">
            {activity.map((a) => (
              <li key={a.id} className="flex flex-wrap gap-x-2">
                <span className="text-neutral-500">{when(a.created_at)}</span>
                <span>{a.kind}</span>
                {a.minutes != null && <span>· {a.minutes} min</span>}
                {a.rating != null && <span>· rated {a.rating}/5</span>}
                {/* Notes are shown as plain text; React escapes them, so they can't inject HTML. */}
                {a.note && (
                  <span className="text-neutral-600 dark:text-neutral-400">· {a.note}</span>
                )}
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
