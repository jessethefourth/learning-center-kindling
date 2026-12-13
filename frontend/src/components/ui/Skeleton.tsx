/**
 * A placeholder block shown while data loads, sized like what will replace it, so nothing jumps
 * when the real content arrives. Hidden from screen readers; the region says aria-busy instead.
 */
export function Skeleton({ className = 'h-4 w-full' }: { className?: string }) {
  return <div aria-hidden className={`skeleton rounded-panel bg-surface-raised ${className}`} />;
}

/** A page's loading state under its header: a few card-shaped blocks. */
export function PageSkeleton({ rows = 3 }: { rows?: number }) {
  return (
    <div aria-busy="true" aria-label="Loading" className="space-y-4">
      {Array.from({ length: rows }, (_, i) => (
        <Skeleton key={i} className="h-24 w-full" />
      ))}
    </div>
  );
}
