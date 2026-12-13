import type { ReactNode } from 'react';

const WIDTHS = { narrow: 'max-w-3xl', normal: 'max-w-5xl', wide: 'max-w-6xl' } as const;

/** The main column's padding and maximum width, the same on every page. */
export function Page({
  width = 'normal',
  children,
}: {
  width?: keyof typeof WIDTHS;
  children: ReactNode;
}) {
  return <div className={`w-full ${WIDTHS[width]} px-4 py-6 md:px-8 md:py-8`}>{children}</div>;
}

/** Top of a page: optional mono line, the title, an optional description, and actions on the right. */
export function PageHeader({
  eyebrow,
  title,
  description,
  actions,
}: {
  eyebrow?: ReactNode;
  title: ReactNode;
  description?: ReactNode;
  actions?: ReactNode;
}) {
  return (
    <header className="mb-6 flex flex-wrap items-end justify-between gap-4">
      <div className="min-w-0">
        {eyebrow && <p className="text-muted font-mono text-label">{eyebrow}</p>}
        <h1 className="text-title mt-1 font-semibold">{title}</h1>
        {description && <p className="text-muted text-secondary mt-2 max-w-2xl">{description}</p>}
      </div>
      {actions}
    </header>
  );
}

/** A section heading inside a page (16/600). */
export function SectionTitle({ children }: { children: ReactNode }) {
  return <h2 className="text-section mb-3 font-semibold">{children}</h2>;
}
