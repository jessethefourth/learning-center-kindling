import { describe, expect, it } from 'vitest';
import { ago, safeHref, wordCount } from '../src/lib/news';

describe('news helpers', () => {
  it('only allows http(s) links', () => {
    expect(safeHref('https://example.com/a')).toBe('https://example.com/a');
    expect(safeHref('javascript:alert(1)')).toBeUndefined();
    expect(safeHref('data:text/html,hi')).toBeUndefined();
    expect(safeHref('not a url')).toBeUndefined();
  });
  it('formats relative times', () => {
    const now = new Date('2026-12-10T12:00:00Z');
    expect(ago('2026-12-10T11:30:00Z', now)).toBe('30 min ago');
    expect(ago('2026-12-10T06:00:00Z', now)).toBe('6 h ago');
    expect(ago('2026-12-05T12:00:00Z', now)).toBe('5 d ago');
    expect(ago(null, now)).toBe('');
  });
  it('counts words', () => {
    expect(wordCount('  uno dos  tres ')).toBe(3);
  });
});
