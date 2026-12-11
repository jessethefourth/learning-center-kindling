import type { MasteryState } from '../api/types';
import { STATE_LABELS } from '../lib/mastery';

/** A small dot drawn the same way the graph draws a topic in this state. */
export function MasteryDot({ state, color = '#737373' }: { state: MasteryState; color?: string }) {
  const base = 'inline-block h-3.5 w-3.5 shrink-0 rounded-full';
  const faint = `${color}1f`; // the color at ~12% opacity (hex alpha)
  const styles: Record<MasteryState, React.CSSProperties> = {
    unknown: { border: `1px dashed ${color}`, backgroundColor: faint },
    learning: { border: `3px solid ${color}`, backgroundColor: faint },
    practiced: {
      border: `2px solid ${color}`,
      background: `conic-gradient(${color} 0 50%, ${faint} 50% 100%)`,
    },
    mastered: { backgroundColor: color },
    tested_out: { backgroundColor: color },
  };
  return <span aria-hidden className={base} style={styles[state]} />;
}

export default function MasteryLegend() {
  const rows: [MasteryState, string][] = [
    ['unknown', STATE_LABELS.unknown],
    ['learning', STATE_LABELS.learning],
    ['practiced', STATE_LABELS.practiced],
    ['mastered', 'Mastered or tested out'],
  ];
  return (
    <ul className="space-y-1 text-xs text-neutral-600 dark:text-neutral-400">
      {rows.map(([state, label]) => (
        <li key={state} className="flex items-center gap-2">
          <MasteryDot state={state} />
          {label}
        </li>
      ))}
    </ul>
  );
}
