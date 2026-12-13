import { NavLink } from 'react-router';
import BackendStatus from './BackendStatus';

const NAV: { to: string; label: string; end?: boolean }[] = [
  { to: '/', label: 'Today', end: true },
  { to: '/next', label: 'Next' },
  { to: '/reviews', label: 'Reviews' },
  { to: '/phrases', label: 'Phrases' },
  { to: '/news', label: 'News' },
  { to: '/careers', label: 'Careers' },
  { to: '/graph', label: 'Graph' },
  { to: '/progress', label: 'Progress' },
  { to: '/build', label: 'Build lessons' },
  { to: '/settings', label: 'Settings' },
];

const item = ({ isActive }: { isActive: boolean }) =>
  `flex min-h-11 items-center rounded-button px-3 no-underline transition-colors ${
    isActive ? 'bg-surface-raised text-text' : 'text-muted hover:bg-surface hover:text-text'
  }`;

/**
 * Fixed on the left on wide windows. On narrow ones it sits above the page and the links wrap
 * into rows, so the content isn't pushed a whole screen down.
 */
export default function Sidebar() {
  return (
    <aside className="border-border flex flex-col gap-4 border-b px-4 py-4 md:sticky md:top-0 md:h-screen md:overflow-y-auto md:border-r md:border-b-0 md:py-6">
      <p className="px-3 font-mono text-[17px] font-semibold">
        kindling<span className="text-accent">_</span>
      </p>
      <nav aria-label="Main" className="flex flex-wrap gap-1 md:flex-col md:flex-nowrap">
        {NAV.map((n) => (
          <NavLink key={n.to} to={n.to} end={n.end} className={item}>
            {n.label}
          </NavLink>
        ))}
      </nav>
      <div className="md:mt-auto">
        <BackendStatus />
      </div>
    </aside>
  );
}
