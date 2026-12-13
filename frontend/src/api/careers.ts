import { useQuery } from '@tanstack/react-query';
import { getJson } from './client';
import type { CareerProgress, CertReadiness } from './types';

export const useCareers = () =>
  useQuery({
    queryKey: ['progress', 'careers'],
    queryFn: () => getJson<CareerProgress[]>('/careers/progress'),
  });

/** One row per cert you're studying or planning (kb/certifications.yaml owner_status). */
export const useCertReadiness = () =>
  useQuery({
    queryKey: ['progress', 'certs'],
    queryFn: () => getJson<CertReadiness[]>('/certs/readiness'),
  });
