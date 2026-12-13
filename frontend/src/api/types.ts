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
  certifications: CertRef[];
};

/** A cert a topic counts toward. short_title ("Network+") is the label shown first. */
export type CertRef = { id: string; title: string; short_title: string; has_objectives: boolean };

/** One official exam objective, e.g. { label: "Network+ 1.4", title: "Explain common ..." }. */
export type ObjectiveLabel = { ref: string; cert_id: string; label: string; title: string };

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

// ---------- recommendations and today (backend/app/api/recommend.py) ----------

export type FactorName =
  | 'career_pull'
  | 'value_per_effort'
  | 'bridge_bonus'
  | 'interest'
  | 'leverage'
  | 'balance'
  | 'freshness';

export type Factor = { value: number; weight: number; contribution: number };

export type Recommendation = {
  topic_id: string;
  title: string;
  field: string;
  state: MasteryState;
  score: number;
  why: string;
  has_lesson: boolean;
  factors: Record<FactorName, Factor>;
};

export type Almost = {
  topic_id: string;
  title: string;
  field: string;
  missing_id: string;
  missing_title: string;
};

export type Recommendations = {
  weights: Record<FactorName, number>;
  items: Recommendation[];
  almost: Almost[];
};

export type TodayItem = {
  kind: 'review' | 'phrase' | 'course' | 'continue' | 'bridge' | 'news' | 'apply' | 'next';
  minutes: number;
  topic_id: string | null;
  title: string;
  why: string;
  ref: string | number | null;
  has_lesson: boolean;
};

export type TodayPlan = { minutes: number; planned: number; items: TodayItem[] };

export type Settings = Record<string, unknown> & {
  weights?: Record<FactorName, number>;
  weekly_hours?: number;
  session_minutes?: number;
  disabled_feeds?: string[];
};

// ---------- lessons, quizzes, reviews, placement walk (backend/app/api/learn.py) ----------

export type BuildLessonInfo = {
  id: string;
  title: string;
  phase: number;
  est_minutes: number;
  teaches: string[];
  has_quiz: boolean;
};

export type ContentIndex = {
  topic_lessons: string[];
  quizzes: string[];
  build_lessons: BuildLessonInfo[];
};

export type Lesson = {
  id: string;
  title: string;
  est_minutes: number;
  sources: string[];
  html: string; // sanitized on the server
  part?: number | null; // which part this is; null for a single-file lesson
  parts?: { part: number; title: string; est_minutes: number }[];
  objectives?: ObjectiveLabel[];
  phrases?: SuggestedPhrase[]; // phrase cards the lesson suggests you add
};

export type QuestionKind = 'multiple_choice' | 'short_answer' | 'order';
export type PublicQuestion = {
  id: string;
  kind: QuestionKind;
  difficulty: number;
  prompt: string;
  choices: string[];
  objective?: ObjectiveLabel | null;
};
export type AnswerValue = string | string[];

export type QuizData = { topic: string; questions: PublicQuestion[]; pass_mark: number };

export type QuizResult = {
  score: number;
  correct: number;
  total: number;
  passed: boolean;
  tested_out: boolean;
  new_review_cards: number;
  results: { id: string; correct: boolean; answer: AnswerValue; explanation: string }[];
};

export type ReviewCard = {
  id: number;
  topic_id: string;
  topic_title: string;
  due_at: string;
  question: PublicQuestion;
};

export type CardAnswer = { answer: AnswerValue; explanation: string; correct: boolean | null };
export type Grade = 'again' | 'hard' | 'good' | 'easy';

export type Walk = {
  active: boolean;
  done: boolean;
  answered: number;
  field: string | null;
  topic_id: string | null;
  topic_title: string | null;
  question: PublicQuestion | null;
  results: Record<string, MasteryState>;
};
export type WalkAnswerResult = {
  correct: boolean;
  answer: AnswerValue;
  explanation: string;
  next: Walk;
};

// ---------- news (backend/app/api/news.py) ----------

export type NewsItem = {
  id: number;
  source_id: string;
  source_title: string;
  url: string;
  title: string;
  summary: string; // plain text: always rendered as text, never as HTML
  lang: 'en' | 'es';
  published_at: string | null;
  topics: string[];
};

export type NewsSource = {
  id: string;
  title: string;
  lang: string;
  fields: string[];
  verified: boolean;
  enabled: boolean;
};

export type NewsSources = { last_refresh: string | null; sources: NewsSource[] };
export type RefreshResult = { added: number; purged: number; errors: Record<string, string> };

// ---------- careers (backend/app/api/careers.py) ----------

export type Exam = {
  code: string;
  version: string;
  launched: string;
  retires_english: string | null;
};

export type Cert = {
  id: string;
  title: string;
  issuer: string;
  owner_status: string | null;
  verified: boolean;
  has_objectives?: boolean;
  status: string | null;
  exams: Exam[];
  domains: string[];
  notes: string | null;
  verified_on: string | null;
  sources: string[];
};

// ---------- certification objectives (GET /api/certs/{id}/objectives) ----------

export type ObjectivePart = {
  topic_id: string;
  topic_title: string;
  part: number | null;
  title: string;
};
export type CertObjective = {
  id: string;
  title: string;
  parts: ObjectivePart[];
  quiz_questions: number;
  done: boolean;
};
export type ExamDomain = { id: string; title: string; weight: number; objectives: CertObjective[] };
export type CertObjectives = {
  id: string;
  title: string;
  short_title: string;
  owner_status: string | null;
  exam_code: string | null;
  domains: ExamDomain[];
  objectives_total: number;
  objectives_done: number;
};

export type CertReadiness = {
  id: string;
  title: string;
  owner_status: 'studying' | 'planned';
  verified: boolean;
  topics_done: number;
  topics_total: number;
  has_objectives?: boolean;
};

export type CareerProgress = {
  id: string;
  title: string;
  fields: string[];
  overlap: boolean;
  priority: number;
  barrier_tier: number;
  barrier_name: string;
  usefulness: { civic: number; demand: number };
  readiness_percent: number;
  hours_done: number;
  hours_total: number;
  topics_done: number;
  topics_total: number;
  next_topics: { id: string; title: string; state: MasteryState; ready: boolean }[];
  stages: { title: string; certs: Cert[] }[];
  certs: Cert[];
  licensing: string | null;
  verified: boolean;
  verified_on: string | null;
  sources: string[];
};

// ---------- Phase 10: outside courses and your own phrase cards ----------

export type SuggestedPhrase = { front: string; back: string };

export type CourseSummary = {
  id: string;
  title: string;
  publisher: string;
  lessons: number;
  status: 'active' | 'unverified';
  passive_done: number;
  active_done: number;
  next_passive: number | null;
  on_today: boolean;
  topic_ids: string[];
};

export type Course = CourseSummary & {
  active_wave_from: number | null;
  minutes_per_lesson: number;
  active_minutes: number;
  notes: string | null;
  sources: string[];
  verified_on: string;
  main_topic: { id: string; title: string };
  topics: { id: string; title: string }[];
  next_active: number | null;
  active_open: boolean;
  active_limit: number;
  ticked_today: boolean;
  today: { minutes: number; passive: number | null; active: number | null; title: string } | null;
  passive_lessons: number[];
  active_lessons: number[];
};

export type Wave = 'passive' | 'active';

export type Phrase = {
  id: number;
  front: string;
  back: string;
  note: string | null;
  source: string | null;
  due_at: string;
  created_at: string;
};

export type PhraseInput = { front: string; back: string; note?: string; source?: string };
export type PhraseList = { total: number; due: number; items: Phrase[] };
