import { keepPreviousData, useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { getJson, sendJson } from './client';
import type { FactorName, Recommendations, Settings, TodayPlan } from './types';

export const useRecommendations = (limit = 20) =>
  useQuery({
    queryKey: ['progress', 'recommendations', limit],
    queryFn: () => getJson<Recommendations>(`/recommendations?limit=${limit}`),
  });

export const useToday = (minutes: number) =>
  useQuery({
    queryKey: ['progress', 'today', minutes],
    queryFn: () => getJson<TodayPlan>(`/today?minutes=${minutes}`),
    // Switching the time budget keeps showing the old plan until the new one arrives: no flash.
    placeholderData: keepPreviousData,
  });

export const useSettings = () =>
  useQuery({ queryKey: ['settings'], queryFn: () => getJson<Settings>('/settings') });

export type SettingsUpdate = {
  weights?: Partial<Record<FactorName, number>>;
  reset_weights?: boolean;
  weekly_hours?: number;
  session_minutes?: number;
  disabled_feeds?: string[];
};

/** Save settings; recommendations and Today depend on them, so refresh those too. */
export function useUpdateSettings() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (body: SettingsUpdate) => sendJson<Settings>('PUT', '/settings', body),
    onSuccess: (data) => {
      qc.setQueryData(['settings'], data);
      return qc.invalidateQueries({ queryKey: ['progress'] });
    },
  });
}
