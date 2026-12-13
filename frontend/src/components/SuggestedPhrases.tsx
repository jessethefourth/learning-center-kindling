import { useState } from 'react';
import { ApiError } from '../api/client';
import { useAddPhrase } from '../api/phrases';
import type { SuggestedPhrase } from '../api/types';
import { Button, TextLink } from './ui';

type Status = 'added' | 'had' | 'error';

/** A lesson's suggested phrase cards, each one a click away from your review deck. */
export default function SuggestedPhrases({
  phrases,
  source,
}: {
  phrases: SuggestedPhrase[];
  source: string;
}) {
  const add = useAddPhrase();
  const [status, setStatus] = useState<Record<number, Status>>({});
  if (phrases.length === 0) return null;

  const addOne = async (i: number) => {
    const p = phrases[i];
    try {
      await add.mutateAsync({ front: p.front, back: p.back, source });
      setStatus((s) => ({ ...s, [i]: 'added' }));
    } catch (e) {
      const had = e instanceof ApiError && e.status === 409;
      setStatus((s) => ({ ...s, [i]: had ? 'had' : 'error' }));
    }
  };
  const remaining = phrases.map((_, i) => i).filter((i) => !status[i] || status[i] === 'error');

  return (
    <div className="border-border mt-6 border-t pt-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h3 className="font-semibold">Phrases to keep</h3>
        <Button
          disabled={add.isPending || remaining.length === 0}
          onClick={async () => {
            for (const i of remaining) await addOne(i);
          }}
        >
          Add all to my phrases
        </Button>
      </div>
      <ul className="mt-2">
        {phrases.map((p, i) => (
          <li
            key={`${p.front}-${i}`}
            className="border-border flex flex-wrap items-center justify-between gap-2 border-b py-2 last:border-b-0"
          >
            <div className="min-w-0 flex-1">
              <p className="text-secondary text-muted">{p.front}</p>
              <p lang="es">{p.back}</p>
            </div>
            {status[i] === 'added' || status[i] === 'had' ? (
              <span className="text-muted text-secondary font-mono">
                {status[i] === 'added' ? 'added' : 'already yours'}
              </span>
            ) : (
              <Button disabled={add.isPending} onClick={() => addOne(i)}>
                {status[i] === 'error' ? 'Retry' : 'Add'}
              </Button>
            )}
          </li>
        ))}
      </ul>
      <p className="text-muted text-secondary mt-2">
        They come back in <TextLink to="/reviews?tab=phrases">Reviews</TextLink>. Edit them in{' '}
        <TextLink to="/phrases">Your phrases</TextLink>.
      </p>
    </div>
  );
}
