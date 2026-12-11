import { useEffect, useState } from 'react';
import { useUpdateSettings } from '../api/recommend';
import type { FactorName } from '../api/types';
import { FACTOR_INFO, FACTOR_ORDER } from '../lib/factors';

/** Colors for the factor bars: one per factor, readable on light and dark. */
export const FACTOR_COLORS: Record<FactorName, string> = {
  career_pull: '#2563eb',
  value_per_effort: '#16a34a',
  bridge_bonus: '#ca8a04',
  interest: '#db2777',
  leverage: '#7c3aed',
  balance: '#0d9488',
  freshness: '#a3a3a3',
};

export default function WeightSliders({ saved }: { saved: Record<FactorName, number> }) {
  const update = useUpdateSettings();
  const [draft, setDraft] = useState(saved);
  useEffect(() => setDraft(saved), [saved]);

  return (
    <section className="rounded border border-neutral-200 p-4 dark:border-neutral-800">
      <h2 className="font-semibold">What matters to you</h2>
      <p className="text-xs text-neutral-500">
        Drag a slider, then let go to save. The list re-ranks.
      </p>
      <ul className="mt-3 space-y-3">
        {FACTOR_ORDER.map((f) => (
          <li key={f}>
            <label className="block text-sm">
              <span className="flex items-center justify-between">
                <span className="flex items-center gap-2">
                  <span
                    className="inline-block h-2.5 w-2.5 rounded-sm"
                    style={{ backgroundColor: FACTOR_COLORS[f] }}
                  />
                  {FACTOR_INFO[f].label}
                </span>
                <span className="tabular-nums text-neutral-500">{draft[f].toFixed(2)}</span>
              </span>
              <input
                type="range"
                min={0}
                max={1}
                step={0.05}
                value={draft[f]}
                className="w-full"
                onChange={(e) => setDraft({ ...draft, [f]: Number(e.target.value) })}
                onPointerUp={() => update.mutate({ weights: { [f]: draft[f] } })}
                onKeyUp={() => update.mutate({ weights: { [f]: draft[f] } })}
              />
              <span className="text-xs text-neutral-500">{FACTOR_INFO[f].help}</span>
            </label>
          </li>
        ))}
      </ul>
      <button
        className="mt-3 text-sm underline"
        onClick={() => update.mutate({ reset_weights: true })}
      >
        Reset to defaults
      </button>
      {update.isError && <p className="text-sm text-red-600">Couldn’t save.</p>}
    </section>
  );
}
