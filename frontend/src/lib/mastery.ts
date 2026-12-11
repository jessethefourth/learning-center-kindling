import type { MasterySource, MasteryState, ProgressMap } from '../api/types';

export const MASTERY_STATES: MasteryState[] = [
  'unknown',
  'learning',
  'practiced',
  'mastered',
  'tested_out',
];

export const STATE_LABELS: Record<MasteryState, string> = {
  unknown: 'Not started',
  learning: 'Learning',
  practiced: 'Practiced',
  mastered: 'Mastered',
  tested_out: 'Tested out',
};

/** Plain-language answer to "why does this topic have this state?" */
export function sourceLabel(source: MasterySource | null): string {
  switch (source) {
    case 'aplus_baseline':
      return 'Assumed from your CompTIA A+';
    case 'placement':
      return 'From your placement check';
    case 'override':
      return 'From your placement check, corrected at kickoff';
    case 'manual':
      return 'You set this';
    default:
      return 'No record yet';
  }
}

export function stateOf(progress: ProgressMap | undefined, topicId: string): MasteryState {
  return progress?.[topicId]?.state ?? 'unknown';
}

export type FieldCounts = Record<MasteryState, number> & { total: number };

/** Count topics in each state, per field. Topics without a record count as `unknown`. */
export function countByField(
  topics: { id: string; field: string }[],
  progress: ProgressMap | undefined,
): Map<string, FieldCounts> {
  const out = new Map<string, FieldCounts>();
  for (const t of topics) {
    let c = out.get(t.field);
    if (!c) {
      c = { unknown: 0, learning: 0, practiced: 0, mastered: 0, tested_out: 0, total: 0 };
      out.set(t.field, c);
    }
    c[stateOf(progress, t.id)] += 1;
    c.total += 1;
  }
  return out;
}
