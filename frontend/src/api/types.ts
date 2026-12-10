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
