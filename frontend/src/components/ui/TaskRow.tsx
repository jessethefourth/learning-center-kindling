import type { ReactNode } from 'react';

/**
 * One row of a numbered queue: mono number, title + muted subtitle, mono duration, an action.
 * On narrow screens the duration and action wrap onto their own right-aligned line (flex-wrap),
 * and min-w-0 lets long titles wrap instead of pushing past the card.
 */
export function TaskRow({
  number,
  title,
  subtitle,
  minutes,
  action,
  tone = 'accent',
}: {
  number: string;
  title: ReactNode;
  subtitle?: ReactNode;
  minutes?: number;
  action: ReactNode;
  tone?: 'accent' | 'bridge';
}) {
  return (
    <li className="border-border flex flex-wrap items-center gap-x-4 gap-y-2 border-b px-4 py-3 last:border-b-0">
      <span
        className={`w-8 flex-none font-mono ${tone === 'bridge' ? 'text-bridge' : 'text-accent'}`}
      >
        {number}
      </span>
      <div className="min-w-0 flex-[1_1_200px]">
        <p className="font-semibold [overflow-wrap:anywhere]">{title}</p>
        {subtitle && (
          <p className="text-muted text-secondary [overflow-wrap:anywhere]">{subtitle}</p>
        )}
      </div>
      <div className="ml-auto flex flex-none items-center gap-4">
        {minutes !== undefined && (
          <span className="text-muted font-mono whitespace-nowrap">{minutes}m</span>
        )}
        {action}
      </div>
    </li>
  );
}
