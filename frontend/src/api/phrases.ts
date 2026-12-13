import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { getJson, sendJson } from './client';
import type { Grade, Phrase, PhraseInput, PhraseList } from './types';

export const usePhrases = (q: string) =>
  useQuery({
    queryKey: ['phrases', 'list', q],
    queryFn: () =>
      getJson<PhraseList>(`/phrases?limit=200${q ? `&q=${encodeURIComponent(q)}` : ''}`),
  });

export const useDuePhrases = () =>
  useQuery({ queryKey: ['phrases', 'due'], queryFn: () => getJson<Phrase[]>('/phrases/due') });

function useRefresh() {
  const qc = useQueryClient();
  return () =>
    Promise.all([
      qc.invalidateQueries({ queryKey: ['phrases'] }),
      qc.invalidateQueries({ queryKey: ['progress', 'today'] }),
    ]);
}

export function useAddPhrase() {
  const refresh = useRefresh();
  return useMutation({
    mutationFn: (p: PhraseInput) => sendJson<Phrase>('POST', '/phrases', p),
    onSuccess: refresh,
  });
}

export function useEditPhrase() {
  const refresh = useRefresh();
  return useMutation({
    mutationFn: ({ id, ...p }: PhraseInput & { id: number }) =>
      sendJson<Phrase>('PUT', `/phrases/${id}`, p),
    onSuccess: refresh,
  });
}

export function useDeletePhrase() {
  const refresh = useRefresh();
  return useMutation({
    mutationFn: (id: number) => sendJson<void>('DELETE', `/phrases/${id}`, {}),
    onSuccess: refresh,
  });
}

export const gradePhrase = (id: number, grade: Grade) =>
  sendJson<Phrase>('POST', `/phrases/${id}/grade`, { grade });
