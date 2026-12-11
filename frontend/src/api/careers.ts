import { useQuery } from '@tanstack/react-query';
import { getJson } from './client';
import type { CareerProgress } from './types';

export const useCareers = () =>
  useQuery({
    queryKey: ['progress', 'careers'],
    queryFn: () => getJson<CareerProgress[]>('/careers/progress'),
  });
