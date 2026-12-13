import { keepPreviousData, useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { getJson, sendJson } from './client';
import type { NewsItem, NewsSources, RefreshResult } from './types';

export type NewsFilter = { field?: string; lang?: 'en' | 'es' };

export const useNews = (f: NewsFilter) => {
  const params = new URLSearchParams({ limit: '100' });
  if (f.field) params.set('field', f.field);
  if (f.lang) params.set('lang', f.lang);
  return useQuery({
    queryKey: ['news', f.field ?? '', f.lang ?? ''],
    queryFn: () => getJson<NewsItem[]>(`/news?${params.toString()}`),
    placeholderData: keepPreviousData, // changing a filter keeps the old list until the new one lands
  });
};

export const useNewsSources = () =>
  useQuery({ queryKey: ['news-sources'], queryFn: () => getJson<NewsSources>('/news/sources') });

export function useRefreshNews() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: () => sendJson<RefreshResult>('POST', '/news/refresh', {}),
    onSettled: () =>
      Promise.all([
        qc.invalidateQueries({ queryKey: ['news'] }),
        qc.invalidateQueries({ queryKey: ['news-sources'] }),
        qc.invalidateQueries({ queryKey: ['progress', 'today'] }),
      ]),
  });
}
