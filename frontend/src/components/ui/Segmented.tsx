/**
 * A row of separate buttons where exactly one is chosen (the time picker, view switches).
 * The chosen one is filled with the accent; aria-pressed tells screen readers which it is.
 */
export function Segmented<T extends string | number>({
  options,
  value,
  onChange,
  label,
}: {
  options: readonly { value: T; label: string }[];
  value: T;
  onChange: (v: T) => void;
  label: string;
}) {
  return (
    <div role="group" aria-label={label} className="flex flex-wrap gap-2">
      {options.map((o) => {
        const on = o.value === value;
        return (
          <button
            key={String(o.value)}
            type="button"
            aria-pressed={on}
            onClick={() => onChange(o.value)}
            className={`rounded-button min-h-11 px-4 font-bold whitespace-nowrap transition-colors ${
              on ? 'bg-accent text-on-accent' : 'bg-surface text-muted hover:text-text'
            }`}
          >
            {o.label}
          </button>
        );
      })}
    </div>
  );
}
