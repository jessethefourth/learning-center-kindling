import { useQuery } from '@tanstack/react-query';
import { describeHealth, fetchHealth } from '../api/health';
import { Panel } from './ui';

/**
 * The sidebar's footer box: where the app is running and whether the backend answers.
 * The port comes from the address bar (5173 with `make web`, 8000 with `make serve`).
 */
export default function BackendStatus() {
  const { data, error } = useQuery({ queryKey: ['health'], queryFn: fetchHealth });
  const ok = data?.status === 'ok';
  const port = window.location.port || '80';
  return (
    <Panel className="text-muted font-mono text-label">
      <p>127.0.0.1:{port}</p>
      <p className="mt-1" title={describeHealth(data ?? null, error ? error.message : null)}>
        <span aria-hidden className={ok ? 'text-accent' : error ? 'text-danger' : 'text-muted'}>
          ●
        </span>{' '}
        {error ? <span className="text-danger">backend offline</span> : 'local only'}
      </p>
    </Panel>
  );
}
