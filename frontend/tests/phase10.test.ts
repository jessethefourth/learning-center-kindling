import { describe, expect, it } from 'vitest';
import type { Course } from '../src/api/types';
import { insertAt, isSpanishTopic } from '../src/lib/accents';
import { activeWaveText, cellState } from '../src/lib/courses';
import { rowAction } from '../src/lib/today';

const course = (over: Partial<Course> = {}): Course => ({
  id: 'course.x',
  title: 'X',
  publisher: 'P',
  lessons: 100,
  status: 'unverified',
  passive_done: 55,
  active_done: 0,
  next_passive: 56,
  on_today: true,
  topic_ids: [],
  active_wave_from: 50,
  minutes_per_lesson: 20,
  active_minutes: 10,
  notes: null,
  sources: [],
  verified_on: '2026-12-13',
  main_topic: { id: 'es.conversation', title: 'Conversation' },
  topics: [],
  next_active: 1,
  active_open: true,
  active_limit: 6,
  ticked_today: false,
  today: null,
  passive_lessons: Array.from({ length: 55 }, (_, i) => i + 1),
  active_lessons: [],
  ...over,
});

describe('accent bar', () => {
  it('inserts at the cursor and replaces a selection', () => {
    expect(insertAt('Que tal', 0, 0, '¿')).toEqual({ text: '¿Que tal', cursor: 1 });
    expect(insertAt('manana', 2, 3, 'ñ')).toEqual({ text: 'mañana', cursor: 3 });
    expect(insertAt('si', null, null, '?')).toEqual({ text: 'si?', cursor: 3 });
    expect(insertAt('ab', 99, -5, 'é')).toEqual({ text: 'abé', cursor: 3 });
  });
  it('only shows for Spanish topics', () => {
    expect(isSpanishTopic('es.subjunctive')).toBe(true);
    expect(isSpanishTopic('net.osi_tcpip')).toBe(false);
    expect(isSpanishTopic(null)).toBe(false);
  });
});

describe('course grid', () => {
  it('marks done, next, open and locked lessons', () => {
    const c = course();
    expect(cellState(c, 'passive', 3)).toBe('done');
    expect(cellState(c, 'passive', 56)).toBe('next');
    expect(cellState(c, 'passive', 80)).toBe('open');
    expect(cellState(c, 'active', 1)).toBe('next');
    expect(cellState(c, 'active', 6)).toBe('open');
    expect(cellState(c, 'active', 7)).toBe('locked');
  });
  it('explains the active wave in plain words', () => {
    expect(activeWaveText(course())).toContain('lesson 1');
    expect(activeWaveText(course({ active_open: false, passive_done: 20, active_limit: 0 }))).toBe(
      'The active wave starts after lesson 50. 30 lessons to go.',
    );
    expect(activeWaveText(course({ next_active: null }))).toContain('caught up');
  });
});

describe('Today rows for phrases and courses', () => {
  it('links to the phrase reviews and the course page', () => {
    expect(rowAction({ kind: 'phrase', topic_id: null }).to).toBe('/reviews?tab=phrases');
    expect(rowAction({ kind: 'course', topic_id: 'es.x', ref: 'course.a b' }).to).toBe(
      '/courses/course.a%20b',
    );
  });
});
