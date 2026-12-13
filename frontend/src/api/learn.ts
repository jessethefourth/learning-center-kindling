import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { ApiError, getJson, sendJson } from './client';
import type {
  AnswerValue,
  CardAnswer,
  ContentIndex,
  Grade,
  Lesson,
  QuizData,
  QuizResult,
  ReviewCard,
  Walk,
  WalkAnswerResult,
} from './types';

const STATIC_MS = 5 * 60 * 1000; // lesson and quiz files only change when the backend restarts
const enc = encodeURIComponent;

export const useContentIndex = () =>
  useQuery({
    queryKey: ['content'],
    queryFn: () => getJson<ContentIndex>('/content'),
    staleTime: STATIC_MS,
  });

/** A lesson (or one part of it), or null when the topic has none yet (404). */
export const useLesson = (kind: 'topic' | 'build', id: string, enabled = true, part = 1) =>
  useQuery({
    queryKey: ['lesson', kind, id, part],
    queryFn: async () => {
      try {
        const query = kind === 'topic' && part > 1 ? `?part=${part}` : '';
        return await getJson<Lesson>(`/lessons/${kind}/${enc(id)}${query}`);
      } catch (e) {
        if (e instanceof ApiError && e.status === 404) return null;
        throw e;
      }
    },
    staleTime: STATIC_MS,
    enabled,
  });

export const useQuiz = (id: string, enabled = true) =>
  useQuery({
    queryKey: ['quiz', id],
    queryFn: () => getJson<QuizData>(`/quizzes/${enc(id)}`),
    staleTime: STATIC_MS,
    enabled,
  });

export function useSubmitQuiz(id: string) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (body: {
      answers: Record<string, AnswerValue>;
      flagged: string[];
      test_out: boolean;
    }) => sendJson<QuizResult>('POST', `/quizzes/${enc(id)}/submit`, body),
    onSuccess: () =>
      Promise.all([
        qc.invalidateQueries({ queryKey: ['progress'] }),
        qc.invalidateQueries({ queryKey: ['reviews'] }),
      ]),
  });
}

export const useDueReviews = () =>
  useQuery({ queryKey: ['reviews', 'due'], queryFn: () => getJson<ReviewCard[]>('/reviews/due') });

export const revealCard = (id: number, given: AnswerValue | null) =>
  sendJson<CardAnswer>('POST', `/reviews/${id}/reveal`, given === null ? {} : { given });

export const gradeCard = (id: number, grade: Grade) =>
  sendJson<{ id: number; due_at: string }>('POST', `/reviews/${id}`, { grade });

export const usePlacementFields = () =>
  useQuery({
    queryKey: ['placement-fields'],
    queryFn: () => getJson<Record<string, number>>('/placement/fields'),
    staleTime: STATIC_MS,
  });

export const useWalk = () =>
  useQuery({ queryKey: ['walk'], queryFn: () => getJson<Walk>('/placement/walk') });

export const startWalk = (fields: string[]) =>
  sendJson<Walk>('POST', '/placement/walk/start', { fields });
export const answerWalk = (question_id: string, answer: AnswerValue) =>
  sendJson<WalkAnswerResult>('POST', '/placement/walk/answer', { question_id, answer });
export const finishWalk = () =>
  sendJson<{ saved: number }>('POST', '/placement/walk/finish', { confirm: true });
export const cancelWalk = () =>
  sendJson<{ cancelled: boolean }>('POST', '/placement/walk/cancel', { confirm: true });
