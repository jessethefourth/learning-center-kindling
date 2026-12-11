// Shapes of the backend's responses (see backend/app/api/kb.py and backend/app/kb/models.py).

export type Domain = { id: string; title: string; color: string };

export type TopicSummary = {
  id: string;
  title: string;
  field: string;
  difficulty: number;
  est_hours: number;
  prereqs: string[];
  is_bridge: boolean;
};

export type Bridge = {
  id: string;
  title: string;
  connects: string[];
  why: string;
  topic: string | null;
};

export type Topic = {
  id: string;
  title: string;
  field: string;
  summary: string;
  prereqs: string[];
  difficulty: number;
  est_hours: number;
  utility: { everyday: number; civic: number; demand: number };
  keywords: string[];
  baseline: string | null;
  barrier_tier: number;
  utility_note: string | null;
  retired: boolean;
};

export type TopicRef = { id: string; title: string; field: string };
export type Ref = { id: string; title: string };

export type TopicDetail = {
  topic: Topic;
  prereqs: TopicRef[];
  unlocks: TopicRef[];
  unlocks_total: number;
  bridges: Bridge[];
  careers: Ref[];
  certifications: Ref[];
};

// ---------- progress (backend/app/api/progress.py) ----------

export type MasteryState = 'unknown' | 'learning' | 'practiced' | 'mastered' | 'tested_out';
export type ManualState = Exclude<MasteryState, 'tested_out'>;
export type MasterySource = 'aplus_baseline' | 'placement' | 'override' | 'manual';

export type Mastery = {
  state: MasteryState;
  confidence: number;
  source: MasterySource | null; // null = no record yet
  updated_at: string | null;
};

/** Topic id -> mastery. Topics missing from the map are `unknown`. */
export type ProgressMap = Record<string, Mastery>;

export type Activity = {
  id: number;
  topic_id: string;
  kind: string;
  minutes: number | null;
  rating: number | null;
  note: string | null;
  created_at: string;
};

export type TopicProgress = { topic_id: string; mastery: Mastery; activity: Activity[] };

export type ActivityIn = { topic_id: string; minutes: number; rating?: number; note?: string };

export type PlacementStatus = {
  imported_on: string | null;
  results_assessed_on: string | null;
  newer_available: boolean;
};
