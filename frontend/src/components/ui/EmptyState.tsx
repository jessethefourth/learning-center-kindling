import type { ReactNode } from 'react';

/** What to show when a list has nothing in it: a short title, a hint, maybe a way forward. */
export function EmptyState({
  title,
  children,
  action,
}: {
  title: string;
  children?: ReactNode;
  action?: ReactNode;
}) {
  return (
    <div className="rounded-panel border-border border border-dashed p-6 text-center">
      <p className="font-semibold">{title}</p>
      {children && <div className="text-muted text-secondary mt-1">{children}</div>}
      {action && <div className="mt-4 flex justify-center">{action}</div>}
    </div>
  );
}
