import type { HTMLAttributes, ReactNode } from 'react';

type Tag = 'section' | 'div' | 'li' | 'article' | 'aside' | 'form';

/** The standard container: surface background, 1px border, 10px corners. */
export function Card({
  as: As = 'section',
  pad = true,
  className = '',
  ...rest
}: HTMLAttributes<HTMLElement> & { as?: Tag; pad?: boolean }) {
  return (
    <As
      className={`rounded-card border-border bg-surface min-w-0 border ${pad ? 'p-4' : ''} ${className}`}
      {...rest}
    />
  );
}

/** A card's title row: section title on the left, optional mono note or link on the right. */
export function CardHeader({ title, aside }: { title: ReactNode; aside?: ReactNode }) {
  return (
    <div className="flex flex-wrap items-baseline justify-between gap-x-3 gap-y-1">
      <h2 className="text-section font-semibold">{title}</h2>
      {aside && <span className="text-muted font-mono text-tag">{aside}</span>}
    </div>
  );
}

/** A smaller box inside a page or card (8px corners): notes, results, the sidebar footer. */
export function Panel({
  raised = false,
  className = '',
  ...rest
}: HTMLAttributes<HTMLDivElement> & { raised?: boolean }) {
  return (
    <div
      className={`rounded-panel border-border border p-3 ${raised ? 'bg-surface-raised' : ''} ${className}`}
      {...rest}
    />
  );
}
