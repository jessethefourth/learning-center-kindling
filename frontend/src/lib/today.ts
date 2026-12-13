import type { TodayItem } from '../api/types';
import { courseHref } from './courses';

export type RowAction = {
  label: string;
  variant: 'primary' | 'secondary' | 'bridge';
  to: string;
};

/**
 * What each Today row's button says and does. Reviews are the one primary action (do these
 * first); bridges get the bridge color; everything else is a quieter secondary button.
 */
export function rowAction(
  item: Pick<TodayItem, 'kind' | 'topic_id'> & { ref?: TodayItem['ref'] },
): RowAction {
  const topic = item.topic_id ? `/topics/${encodeURIComponent(item.topic_id)}` : null;
  switch (item.kind) {
    case 'review':
      return { label: 'Let’s go', variant: 'primary', to: '/reviews' };
    case 'phrase':
      return { label: 'Review', variant: 'secondary', to: '/reviews?tab=phrases' };
    case 'course':
      return {
        label: 'Open',
        variant: 'secondary',
        to: typeof item.ref === 'string' ? courseHref(item.ref) : '/courses',
      };
    case 'continue':
      return { label: 'Continue', variant: 'secondary', to: topic ?? '/next' };
    case 'bridge':
      return { label: 'Try it', variant: 'bridge', to: topic ?? '/graph' };
    case 'news':
      return { label: 'Open', variant: 'secondary', to: '/news' };
    default:
      return { label: 'Open', variant: 'secondary', to: topic ?? '/next' };
  }
}

/** Queue numbers are two digits, like a terminal listing: 01, 02, ... */
export const queueNumber = (i: number) => String(i + 1).padStart(2, '0');

/** "sat 2026-12-12": the mono date line at the top of Today, in local time. */
export function dateLine(d: Date): string {
  const day = d.toLocaleDateString('en-US', { weekday: 'short' }).toLowerCase();
  const iso = [d.getFullYear(), d.getMonth() + 1, d.getDate()]
    .map((n, i) => String(n).padStart(i === 0 ? 4 : 2, '0'))
    .join('-');
  return `${day} ${iso}`;
}
