import { useQuery } from '@tanstack/react-query';
import { getJson } from './client';
import type { Bridge, Domain, TopicDetail, TopicSummary } from './types';

// The knowledge base only changes when the backend restarts, so cached answers stay good.
const KB_STALE_MS = 5 * 60 * 1000;

export const useDomains = () =>
  useQuery({
    queryKey: ['domains'],
    queryFn: () => getJson<Domain[]>('/domains'),
    staleTime: KB_STALE_MS,
  });

export const useTopics = () =>
  useQuery({
    queryKey: ['topics'],
    queryFn: () => getJson<TopicSummary[]>('/topics'),
    staleTime: KB_STALE_MS,
  });

export const useBridges = () =>
  useQuery({
    queryKey: ['bridges'],
    queryFn: () => getJson<Bridge[]>('/bridges'),
    staleTime: KB_STALE_MS,
  });

export const useTopic = (id: string) =>
  useQuery({
    queryKey: ['topic', id],
    // encodeURIComponent: whatever is in the address bar is sent as data, never as extra path.
    queryFn: () => getJson<TopicDetail>(`/topics/${encodeURIComponent(id)}`),
    staleTime: KB_STALE_MS,
  });
