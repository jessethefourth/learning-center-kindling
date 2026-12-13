import type { Course, Wave } from '../api/types';

export type CellState = 'done' | 'next' | 'open' | 'locked';

/**
 * How one lesson looks in a wave's grid:
 * done (ticked), next (the one to do now), open (can be ticked), locked (the active wave hasn't
 * reached it yet). Passive lessons are never locked, so you can tick work you did elsewhere.
 */
export function cellState(c: Course, wave: Wave, n: number): CellState {
  const done = wave === 'passive' ? c.passive_lessons : c.active_lessons;
  if (done.includes(n)) return 'done';
  if ((wave === 'passive' ? c.next_passive : c.next_active) === n) return 'next';
  if (wave === 'active' && n > c.active_limit) return 'locked';
  return 'open';
}

/** In plain words: where the active wave stands. */
export function activeWaveText(c: Course): string {
  if (c.active_wave_from === null) return 'This course has one wave.';
  if (!c.active_open)
    return `The active wave starts after lesson ${c.active_wave_from}. ${
      c.active_wave_from - c.passive_done
    } lessons to go.`;
  if (c.next_active === null)
    return 'Active wave caught up. The next review unlocks with your next new lesson.';
  return `Next active review: lesson ${c.next_active} (you can go up to lesson ${c.active_limit}).`;
}

export const courseHref = (id: string) => `/courses/${encodeURIComponent(id)}`;
