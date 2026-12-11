import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { getJson, sendJson } from './client';
import type {
  Activity,
  ActivityIn,
  ManualState,
  PlacementStatus,
  ProgressMap,
  TopicProgress,
} from './types';

export const useProgress = () =>
  useQuery({ queryKey: ['progress'], queryFn: () => getJson<ProgressMap>('/progress') });

export const useTopicProgress = (id: string) =>
  useQuery({
    queryKey: ['progress', id],
    queryFn: () => getJson<TopicProgress>(`/progress/${encodeURIComponent(id)}`),
  });

export const usePlacementStatus = () =>
  useQuery({
    queryKey: ['placement-status'],
    queryFn: () => getJson<PlacementStatus>('/placement/status'),
  });

/**
 * After any change, mark every 'progress' answer as out of date. TanStack Query then fetches
 * them again, so the graph, the topic page and the progress page all show the new state.
 */
function useRefreshProgress() {
  const qc = useQueryClient();
  return () => qc.invalidateQueries({ queryKey: ['progress'] });
}

export function useSetState(id: string) {
  const refresh = useRefreshProgress();
  return useMutation({
    mutationFn: (state: ManualState) =>
      sendJson<TopicProgress>('PUT', `/progress/${encodeURIComponent(id)}`, { state }),
    onSuccess: refresh,
  });
}

export function useLogActivity() {
  const refresh = useRefreshProgress();
  return useMutation({
    mutationFn: (body: ActivityIn) => sendJson<Activity>('POST', '/activity', body),
    onSuccess: refresh,
  });
}

export function useReimportPlacement() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: () =>
      sendJson<{ imported_topics: number; assessed_on: string }>('POST', '/placement/import', {
        confirm: true,
      }),
    onSuccess: () =>
      Promise.all([
        qc.invalidateQueries({ queryKey: ['progress'] }),
        qc.invalidateQueries({ queryKey: ['placement-status'] }),
      ]),
  });
}
