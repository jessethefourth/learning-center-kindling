import { useState } from 'react';
import type { Cert } from '../api/types';
import { safeHref } from '../lib/news';

/** A certification. Facts (exam codes, dates) appear only when verified, always with date and source. */
export default function CertChip({ cert }: { cert: Cert }) {
  const [open, setOpen] = useState(false);
  const earned = cert.owner_status === 'earned';
  return (
    <span className="inline-block align-top">
      <button
        onClick={() => setOpen(!open)}
        aria-expanded={open}
        className={`rounded border px-2 py-0.5 text-xs ${
          earned
            ? 'border-green-600 bg-green-600/10'
            : cert.verified
              ? 'border-neutral-400'
              : 'border-dashed border-neutral-400 text-neutral-500'
        }`}
      >
        {cert.title}
        {earned && ' ✓'}
        {!cert.verified && ' · unverified'}
      </button>
      {open && (
        <span className="mt-1 block max-w-md rounded bg-neutral-100 p-2 text-xs dark:bg-neutral-900">
          {cert.verified ? (
            <>
              {cert.exams.map((e) => (
                <span key={e.code} className="block">
                  Exam {e.code} ({e.version}), launched {e.launched}
                  {e.retires_english && `, English retires ${e.retires_english}`}
                </span>
              ))}
              {cert.domains.length > 0 && (
                <span className="block">Domains: {cert.domains.join(', ')}</span>
              )}
              {cert.notes && <span className="mt-1 block">{cert.notes}</span>}
              <span className="mt-1 block text-neutral-500">
                Verified {cert.verified_on} ·{' '}
                {cert.sources.map((s, i) => (
                  <span key={s}>
                    {i > 0 && ' · '}
                    <a
                      className="underline"
                      href={safeHref(s)}
                      target="_blank"
                      rel="noopener noreferrer"
                    >
                      {new URL(s).hostname}
                    </a>
                  </span>
                ))}
              </span>
            </>
          ) : (
            <span className="block text-neutral-600 dark:text-neutral-400">
              {cert.issuer}. Exam codes, dates and requirements aren&apos;t shown until this record
              is checked against the issuer&apos;s site and given a source and date.
            </span>
          )}
        </span>
      )}
    </span>
  );
}
