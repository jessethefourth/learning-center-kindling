import { useQuery } from '@tanstack/react-query';
import { describeHealth, fetchHealth } from '../api/health';

/** A small line in the footer showing whether the backend is reachable. */
export default function BackendStatus() {
  const { data, error } = useQuery({ queryKey: ['health'], queryFn: fetchHealth });
  return (
    <span className="text-xs text-neutral-500">
      {describeHealth(data ?? null, error ? error.message : null)}
    </span>
  );
}
