import { Link } from 'react-router';
import { useDomains, useTopics } from '../api/kb';
import { usePlacementStatus, useProgress, useReimportPlacement } from '../api/progress';
import type { MasteryState } from '../api/types';
import { MasteryDot } from '../components/MasteryLegend';
import { countByField, STATE_LABELS } from '../lib/mastery';
import { Button, Card, CardHeader, Notice, Page, PageHeader, PageSkeleton } from '../components/ui';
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
    <Card className="mt-6">
      <CardHeader title="Placement" />
      <p className="text-secondary mt-1">
        {imported_on
          ? `Your starting point came from the placement check on ${imported_on}.`
          : 'No placement imported yet.'}
      </p>
      {newer_available ? (
        <div className="mt-3">
          <Button variant="primary" onClick={run} disabled={reimport.isPending}>
            Import the newer results ({results_assessed_on})
          </Button>
        </div>
      ) : (
        <p className="text-muted text-secondary mt-2">
          To retake it: open <code>docs/placement-assessment.html</code>, replace{' '}
          <code>kb/placement_results.yaml</code> with the new results, review{' '}
          <code>kb/placement_overrides.yaml</code>, and restart <code>make api</code>. An import
          button appears here. Or take the shorter{' '}
          <Link to="/placement">in-app placement check</Link> for fields that have quiz questions.
        </p>
      )}
      {reimport.isSuccess && (
        <Notice tone="success" className="mt-2">
          Imported {reimport.data.imported_topics} topics.
        </Notice>
      )}
      {reimport.isError && (
        <Notice tone="danger" className="mt-2">
          The import failed.
        </Notice>
      )}
    </Card>
  );
}

export default function ProgressPage() {
  const domains = useDomains();
  const topics = useTopics();
  const progress = useProgress();

  const header = <PageHeader title="Your progress" />;
  if (domains.error || topics.error || progress.error) {
    return (
      <Page>
        {header}
        <Notice tone="danger">Couldn&apos;t load progress. Is `make api` running?</Notice>
      </Page>
    );
  }
  if (!domains.data || !topics.data || !progress.data)
    return (
      <Page>
        {header}
        <PageSkeleton rows={2} />
      </Page>
    );

  const counts = countByField(topics.data, progress.data);

  return (
    <Page>
      {header}
      <Card pad={false} className="overflow-x-auto">
        <table className="text-secondary w-full">
          <thead>
            <tr className="text-muted border-border border-b text-left">
              <th className="px-4 py-3 font-normal">Field</th>
              {COLUMNS.map((s) => (
                <th key={s} className="px-3 py-3 text-right font-normal">
                  <span className="inline-flex items-center gap-2">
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
                <tr key={d.id} className="border-border border-b last:border-b-0">
                  <td className="px-4 py-2">
                    <span className="inline-flex items-center gap-2">
                      <span
                        aria-hidden
                        className="inline-block h-3 w-3 rounded-full"
                        style={{ backgroundColor: fieldColor(d) }}
                      />
                      {d.title}
                    </span>
                  </td>
                  {COLUMNS.map((s) => (
                    <td key={s} className="px-3 py-2 text-right font-mono">
                      {c[s] || <span className="text-muted">·</span>}
                    </td>
                  ))}
                </tr>
              );
            })}
          </tbody>
        </table>
      </Card>
      <p className="text-muted text-label mt-3">
        Open any topic from the <Link to="/graph">graph</Link> to change its state or log a session.
      </p>
      <PlacementBox />
    </Page>
  );
}
