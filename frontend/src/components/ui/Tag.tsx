import { Link } from 'react-router';

type Tone = 'accent' | 'bridge' | 'muted';
const TONES: Record<Tone, string> = {
  accent: 'text-accent',
  bridge: 'text-bridge',
  muted: 'text-muted',
};

/** A topic ID or short label in 12px mono. Plain text: not clickable. */
export function Tag({
  children,
  tone = 'accent',
  title,
}: {
  children: string;
  tone?: Tone;
  title?: string;
}) {
  return (
    <span title={title} className={`font-mono text-tag ${TONES[tone]}`}>
      {children}
    </span>
  );
}

/** A clickable chip that opens a topic: 44px tall so it's easy to hit. */
export function TopicChip({
  id,
  label,
  dashed = false,
  title,
  children,
}: {
  id: string;
  label: string;
  dashed?: boolean;
  title?: string;
  children?: React.ReactNode;
}) {
  return (
    <Link
      to={`/topics/${encodeURIComponent(id)}`}
      title={title}
      className={`rounded-button bg-surface text-text hover:bg-surface-raised inline-flex min-h-11 items-center gap-2 border px-3 no-underline transition-colors ${
        dashed ? 'border-border text-muted border-dashed' : 'border-border'
      }`}
    >
      {children}
      {label}
    </Link>
  );
}
