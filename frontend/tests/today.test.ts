import { describe, expect, it } from 'vitest';
import { dateLine, queueNumber, rowAction } from '../src/lib/today';

describe('Today queue rows', () => {
  it('makes reviews the primary action and bridges the bridge color', () => {
    expect(rowAction({ kind: 'review', topic_id: null })).toEqual({
      label: 'Let’s go',
      variant: 'primary',
      to: '/reviews',
    });
    expect(rowAction({ kind: 'bridge', topic_id: 'elec.ohms_law' })).toMatchObject({
      variant: 'bridge',
      to: '/topics/elec.ohms_law',
    });
    expect(rowAction({ kind: 'continue', topic_id: 'net.subnetting' })).toMatchObject({
      label: 'Continue',
      variant: 'secondary',
    });
  });
  it('sends everything else somewhere sensible with a secondary button', () => {
    expect(rowAction({ kind: 'news', topic_id: null })).toMatchObject({ to: '/news' });
    expect(rowAction({ kind: 'next', topic_id: null })).toMatchObject({
      label: 'Open',
      variant: 'secondary',
      to: '/next',
    });
  });
  it('encodes topic ids in links', () => {
    expect(rowAction({ kind: 'apply', topic_id: 'a/b' }).to).toBe('/topics/a%2Fb');
  });
  it('numbers rows with two digits', () => {
    expect([0, 8, 11].map(queueNumber)).toEqual(['01', '09', '12']);
  });
  it('writes the date line in local time', () => {
    expect(dateLine(new Date(2026, 11, 12, 23, 30))).toBe('sat 2026-12-12');
    expect(dateLine(new Date(2027, 0, 4))).toBe('mon 2027-01-04');
  });
});
