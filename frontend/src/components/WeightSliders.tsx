import { useEffect, useState } from 'react';
import { useUpdateSettings } from '../api/recommend';
import type { FactorName } from '../api/types';
import { FACTOR_COLORS, FACTOR_INFO, FACTOR_ORDER } from '../lib/factors';
import { Button, Card, CardHeader, Notice } from './ui';

export default function WeightSliders({ saved }: { saved: Record<FactorName, number> }) {
  const update = useUpdateSettings();
  const [draft, setDraft] = useState(saved);
  useEffect(() => setDraft(saved), [saved]);

  return (
    <Card>
      <CardHeader title="What matters to you" />
      <p className="text-muted text-secondary mt-1">
        Drag a slider, then let go to save. The list re-ranks.
      </p>
      <ul className="mt-4 space-y-4">
        {FACTOR_ORDER.map((f) => (
          <li key={f}>
            <label className="block">
              <span className="flex items-center justify-between gap-2">
                <span className="flex items-center gap-2">
                  <span
                    aria-hidden
                    className="inline-block h-3 w-3 rounded-full"
                    style={{ backgroundColor: FACTOR_COLORS[f] }}
                  />
                  {FACTOR_INFO[f].label}
                </span>
                <span className="text-muted font-mono text-label">{draft[f].toFixed(2)}</span>
              </span>
              <input
                type="range"
                min={0}
                max={1}
                step={0.05}
                value={draft[f]}
                className="h-11 w-full"
                onChange={(e) => setDraft({ ...draft, [f]: Number(e.target.value) })}
                onPointerUp={() => update.mutate({ weights: { [f]: draft[f] } })}
                onKeyUp={() => update.mutate({ weights: { [f]: draft[f] } })}
              />
              <span className="text-muted text-label block">{FACTOR_INFO[f].help}</span>
            </label>
          </li>
        ))}
      </ul>
      <div className="mt-4">
        <Button onClick={() => update.mutate({ reset_weights: true })}>Reset to defaults</Button>
      </div>
      {update.isError && (
        <Notice tone="danger" className="mt-2">
          Couldn’t save.
        </Notice>
      )}
    </Card>
  );
}
