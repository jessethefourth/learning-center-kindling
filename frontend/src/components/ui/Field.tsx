import type { InputHTMLAttributes, SelectHTMLAttributes } from 'react';

const FIELD =
  'min-h-11 rounded-button border border-border bg-surface-raised px-3 text-text ' +
  'placeholder:text-muted transition-colors hover:border-muted disabled:opacity-50';

/** A text, number or password box, 44px tall. */
export function Input({ className = '', ...rest }: InputHTMLAttributes<HTMLInputElement>) {
  return <input className={`${FIELD} ${className}`} {...rest} />;
}

/** A dropdown, 44px tall. */
export function Select({ className = '', ...rest }: SelectHTMLAttributes<HTMLSelectElement>) {
  return <select className={`${FIELD} ${className}`} {...rest} />;
}

/** A checkbox with its label; the whole 44px row is clickable. */
export function Checkbox({
  label,
  className = '',
  ...rest
}: Omit<InputHTMLAttributes<HTMLInputElement>, 'type'> & { label: React.ReactNode }) {
  return (
    <label className={`flex min-h-11 cursor-pointer items-center gap-3 ${className}`}>
      <input type="checkbox" {...rest} />
      <span className="min-w-0 flex-1">{label}</span>
    </label>
  );
}
