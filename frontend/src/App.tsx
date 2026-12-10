import { useEffect, useState } from 'react';
import { describeHealth, fetchHealth, type Health } from './api/health';

export default function App() {
  const [health, setHealth] = useState<Health | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchHealth()
      .then(setHealth)
      .catch((e: unknown) => setError(e instanceof Error ? e.message : String(e)));
  }, []);

  return (
    <main>
      <h1>Hello from Kindling</h1>
      <p>{describeHealth(health, error)}</p>
    </main>
  );
}
