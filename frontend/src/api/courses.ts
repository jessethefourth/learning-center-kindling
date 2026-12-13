import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { getJson, sendJson } from './client';
import type { Course, CourseSummary, Wave } from './types';

const enc = encodeURIComponent;

// Under 'progress' so the Today plan and activity refresh with them.
export const useCourses = () =>
  useQuery({
    queryKey: ['progress', 'courses'],
    queryFn: () => getJson<CourseSummary[]>('/courses'),
  });

export const useCourse = (id: string) =>
  useQuery({
    queryKey: ['progress', 'course', id],
    queryFn: () => getJson<Course>(`/courses/${enc(id)}`),
  });

type Change =
  | { kind: 'tick'; lesson: number; wave: Wave }
  | { kind: 'untick'; lesson: number; wave: Wave }
  | { kind: 'through'; through: number }
  | { kind: 'today'; on: boolean };

function send(id: string, c: Change): Promise<Course> {
  const base = `/courses/${enc(id)}`;
  switch (c.kind) {
    case 'tick':
      return sendJson('POST', `${base}/lessons`, { lesson: c.lesson, wave: c.wave });
    case 'untick':
      return sendJson('DELETE', `${base}/lessons/${c.wave}/${c.lesson}`, {});
    case 'through':
      return sendJson('POST', `${base}/mark-through`, { through: c.through });
    case 'today':
      return sendJson('PUT', `${base}/today`, { on: c.on });
  }
}

/** Every change answers with the course's new state, so the page updates without a refetch. */
export function useCourseChange(id: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (c: Change) => send(id, c),
    onSuccess: (course) => {
      qc.setQueryData(['progress', 'course', id], course);
      void qc.invalidateQueries({ queryKey: ['progress'] });
    },
  });
}
