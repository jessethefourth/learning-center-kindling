import { describe, expect, it } from 'vitest';
import { BUDGETS, FACTOR_ORDER, minutesByKind } from '../src/lib/factors';

describe('Today helpers', () => {
  it('offers the four budgets from the spec', () => {
    expect(BUDGETS.map((b) => b.minutes)).toEqual([15, 30, 60, 120]);
  });
  it('totals minutes by kind', () => {
    expect(
      minutesByKind([
        { kind: 'review', minutes: 1 },
        { kind: 'review', minutes: 1 },
        { kind: 'next', minutes: 30 },
      ]),
    ).toEqual({ review: 2, next: 30 });
  });
  it('lists all seven recommender factors', () => {
    expect(FACTOR_ORDER).toHaveLength(7);
  });
});
