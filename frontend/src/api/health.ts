export type Health = { status: string };

/** Ask the backend whether it's running. */
export async function fetchHealth(): Promise<Health> {
  const response = await fetch('/api/health');
  if (!response.ok) throw new Error(`Backend answered ${response.status}`);
  return (await response.json()) as Health;
}

/** Turn the health result into a sentence for the screen. */
export function describeHealth(health: Health | null, error: string | null): string {
  if (error) return `Backend not reachable (${error}). Is \`make api\` running?`;
  if (!health) return 'Checking backend…';
  return health.status === 'ok' ? 'Backend says: ok' : `Backend says: ${health.status}`;
}
