import { describe, expect, it } from 'vitest';
import type { ProgressMap } from '../src/api/types';
import { countByField, sourceLabel, stateOf } from '../src/lib/mastery';

const progress: ProgressMap = {
  'net.osi': { state: 'learning', confidence: 0.2, source: 'placement', updated_at: null },
  'net.ports': { state: 'tested_out', confidence: 0.7, source: 'placement', updated_at: null },
};

describe('mastery helpers', () => {
  it('treats a topic with no record as unknown', () => {
    expect(stateOf(progress, 'net.subnetting')).toBe('unknown');
    expect(stateOf(undefined, 'net.osi')).toBe('unknown');
  });

  it('counts states per field', () => {
    const counts = countByField(
      [
        { id: 'net.osi', field: 'net' },
        { id: 'net.ports', field: 'net' },
        { id: 'net.subnetting', field: 'net' },
        { id: 'elec.ohms', field: 'elec' },
      ],
      progress,
    );
    expect(counts.get('net')).toMatchObject({ learning: 1, tested_out: 1, unknown: 1, total: 3 });
    expect(counts.get('elec')).toMatchObject({ unknown: 1, total: 1 });
  });

  it('explains where a state came from', () => {
    expect(sourceLabel('manual')).toBe('You set this');
    expect(sourceLabel(null)).toBe('No record yet');
  });
});
