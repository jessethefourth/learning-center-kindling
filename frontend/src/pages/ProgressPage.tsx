import { Link } from 'react-router';
import { useDomains, useTopics } from '../api/kb';
import { usePlacementStatus, useProgress, useReimportPlacement } from '../api/progress';
import type { MasteryState } from '../api/types';
import { MasteryDot } from '../components/MasteryLegend';
import { countByField, STATE_LABELS } from '../lib/mastery';
import { fieldColor } from '../lib/graphElements';

const COLUMNS: MasteryState[] = ['unknown', 'learning', 'practiced', 'mastered', 'tested_out'];

function PlacementBox() {
  const status = usePlacementStatus();
  const reimport = useReimportPlacement();
  if (!status.data) return null;
  const { imported_on, results_assessed_on, newer_available } = status.data;

  const run = () => {
    const ok = window.confirm(
      'Re-import kb/placement_results.yaml? Topics from the old placement are replaced. ' +
        'Topics you set by hand are kept.',
    );
    if (ok) reimport.mutate();
  };

  return (
    <section className="mt-6 rounded border border-neutral-200 p-4 text-sm dark:border-neutral-800">
      <h2 className="font-semibold">Placement</h2>
      <p className="mt-1">
        {imported_on
          ? `Your starting point came from the placement check on ${imported_on}.`
          : 'No placement imported yet.'}
      </p>
      {newer_available ? (
        <button
          onClick={run}
          disabled={reimport.isPending}
          className="mt-2 rounded bg-neutral-900 px-3 py-1 text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
        >
          Import the newer results ({results_assessed_on})
        </button>
      ) : (
        <p className="mt-1 text-neutral-500">
          To retake it: open <code>docs/placement-assessment.html</code>, replace{' '}
          <code>kb/placement_results.yaml</code> with the new results, review{' '}
          <code>kb/placement_overrides.yaml</code>, and restart <code>make api</code>. An import
          button appears here. Or take the shorter{' '}
          <Link className="underline" to="/placement">
            in-app placement check
          </Link>{' '}
          for fields that have quiz questions.
        </p>
      )}
      {reimport.isSuccess && (
        <p className="mt-1 text-green-700">Imported {reimport.data.imported_topics} topics.</p>
      )}
      {reimport.isError && <p className="mt-1 text-red-600">The import failed.</p>}
    </section>
  );
}

export default function ProgressPage() {
  const domains = useDomains();
  const topics = useTopics();
  const progress = useProgress();

  if (domains.error || topics.error || progress.error) {
    return <p className="p-6 text-red-600">Couldn&apos;t load progress. Is `make api` running?</p>;
  }
  if (!domains.data || !topics.data || !progress.data) return <p className="p-6">Loading…</p>;

  const counts = countByField(topics.data, progress.data);

  return (
    <article className="mx-auto max-w-4xl p-6">
      <h1 className="text-2xl font-bold">Your progress</h1>
      <div className="mt-4 overflow-x-auto">
        <table className="w-full text-sm">
          <thead>
            <tr className="text-left text-neutral-500">
              <th className="py-1 pr-3 font-normal">Field</th>
              {COLUMNS.map((s) => (
                <th key={s} className="px-2 py-1 text-right font-normal">
                  <span className="inline-flex items-center gap-1">
                    <MasteryDot state={s} />
                    {STATE_LABELS[s]}
                  </span>
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {domains.data.map((d) => {
              const c = counts.get(d.id);
              if (!c) return null;
              return (
                <tr key={d.id} className="border-t border-neutral-200 dark:border-neutral-800">
                  <td className="py-1 pr-3">
                    <span className="inline-flex items-center gap-2">
                      <span
                        className="inline-block h-3 w-3 rounded-full"
                        style={{ backgroundColor: fieldColor(d) }}
                      />
                      {d.title}
                    </span>
                  </td>
                  {COLUMNS.map((s) => (
                    <td key={s} className="px-2 py-1 text-right tabular-nums">
                      {c[s] || <span className="text-neutral-400">·</span>}
                    </td>
                  ))}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
      <p className="mt-2 text-xs text-neutral-500">
        Open any topic from the{' '}
        <Link className="underline" to="/graph">
          graph
        </Link>{' '}
        to change its state or log a session.
      </p>
      <PlacementBox />
    </article>
  );
}
