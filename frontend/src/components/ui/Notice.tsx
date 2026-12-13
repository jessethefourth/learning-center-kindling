import type { ReactNode } from 'react';

/** A one-line status message. `danger` for errors, `success` for "saved"/"done". */
export function Notice({
  tone,
  children,
  className = '',
}: {
  tone: 'danger' | 'success' | 'muted';
  children: ReactNode;
  className?: string;
}) {
  const color = { danger: 'text-danger', success: 'text-accent-text', muted: 'text-muted' }[tone];
  return (
    <p
      role={tone === 'danger' ? 'alert' : 'status'}
      className={`text-secondary ${color} ${className}`}
    >
      {children}
    </p>
  );
}
