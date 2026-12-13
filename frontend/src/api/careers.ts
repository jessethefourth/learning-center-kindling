import { useQuery } from '@tanstack/react-query';
import { getJson } from './client';
import type { CareerProgress, CertObjectives, CertReadiness } from './types';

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

/** The official exam outline with the lesson parts that teach each objective. */
export const useCertObjectives = (id: string) =>
  useQuery({
    // Under 'progress' so it refreshes with mastery (the "done" marks come from it).
    queryKey: ['progress', 'cert-objectives', id],
    queryFn: () => getJson<CertObjectives>(`/certs/${encodeURIComponent(id)}/objectives`),
  });
