import type { FactorName } from '../api/types';

/** Plain-language names and one-line explanations for the recommender's factors. */
export const FACTOR_INFO: Record<FactorName, { label: string; help: string }> = {
  career_pull: {
    label: 'Career pull',
    help: 'How much it moves you along a career you care about',
  },
  value_per_effort: { label: 'Value for effort', help: 'Usefulness divided by the hours it takes' },
  bridge_bonus: { label: 'Bridge bonus', help: 'Connects a field you know to another one' },
  interest: { label: 'Interest', help: 'Fields you said you enjoy, and how study there has gone' },
  leverage: { label: 'Leverage', help: 'How many topics it opens up after it' },
  balance: { label: 'Balance', help: "Favors fields you haven't studied this week" },
  freshness: { label: 'Freshness', help: 'A small daily shuffle so the list stays lively' },
};

export const FACTOR_ORDER = Object.keys(FACTOR_INFO) as FactorName[];

/** Budget buttons on the Today screen (minutes). */
export const BUDGETS = [
  { minutes: 15, label: '15 min' },
  { minutes: 30, label: '30 min' },
  { minutes: 60, label: '1 hr' },
  { minutes: 120, label: '2 hr+' },
] as const;

/** Sum the planned minutes by kind, for the Today summary line. */
export function minutesByKind(items: { kind: string; minutes: number }[]): Record<string, number> {
  const out: Record<string, number> = {};
  for (const i of items) out[i.kind] = (out[i.kind] ?? 0) + i.minutes;
  return out;
}
