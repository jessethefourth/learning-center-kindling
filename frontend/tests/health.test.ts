import { describe, expect, it } from 'vitest';
import { describeHealth } from '../src/api/health';

describe('describeHealth', () => {
  it('reports ok', () => {
    expect(describeHealth({ status: 'ok' }, null)).toBe('Backend says: ok');
  });
  it('reports waiting before an answer arrives', () => {
    expect(describeHealth(null, null)).toBe('Checking backend…');
  });
  it('explains an error', () => {
    expect(describeHealth(null, 'Failed to fetch')).toContain('make api');
  });
});

describe('dev server config', () => {
  it('binds to loopback only', async () => {
    const { DEV_HOST } = await import('../vite.config');
    expect(DEV_HOST).toBe('127.0.0.1');
  });
});
