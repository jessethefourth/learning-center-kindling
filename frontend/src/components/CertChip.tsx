import { useState } from 'react';
import { Link } from 'react-router';
import type { Cert } from '../api/types';
import { safeHref } from '../lib/news';
import { Panel } from './ui';

/** A certification. Facts (exam codes, dates) appear only when verified, always with date and source. */
export default function CertChip({ cert }: { cert: Cert }) {
  const [open, setOpen] = useState(false);
  const earned = cert.owner_status === 'earned';
  return (
    <span className="inline-block max-w-full align-top">
      <button
        type="button"
        onClick={() => setOpen(!open)}
        aria-expanded={open}
        className={`rounded-button bg-surface hover:bg-surface-raised inline-flex min-h-11 items-center gap-2 border px-3 text-secondary transition-colors ${
          earned
            ? 'border-accent text-accent-text'
            : cert.verified
              ? 'border-border text-text'
              : 'border-border text-muted border-dashed'
        }`}
      >
        {cert.title}
        {earned && ' ✓'}
        {!cert.verified && <span className="font-mono text-tag">unverified</span>}
      </button>
      {open && (
        <Panel raised className="text-secondary mt-2 block max-w-md space-y-1">
          {cert.verified ? (
            <>
              {cert.exams.map((e) => (
                <span key={e.code} className="block">
                  Exam <span className="font-mono">{e.code}</span> ({e.version}), launched{' '}
                  <span className="font-mono">{e.launched}</span>
                  {e.retires_english && (
                    <>
                      , English retires <span className="font-mono">{e.retires_english}</span>
                    </>
                  )}
                </span>
              ))}
              {cert.domains.length > 0 && (
                <span className="block">Domains: {cert.domains.join(', ')}</span>
              )}
              {cert.notes && <span className="block">{cert.notes}</span>}
              {cert.has_objectives && (
                <Link
                  to={`/certs/${encodeURIComponent(cert.id)}`}
                  className="text-accent-text inline-flex min-h-11 items-center underline-offset-4 hover:underline"
                >
                  Exam objectives and lessons →
                </Link>
              )}
              <span className="text-muted block text-label">
                Verified <span className="font-mono">{cert.verified_on}</span> ·{' '}
                {cert.sources.map((s, i) => (
                  <span key={s}>
                    {i > 0 && ' · '}
                    <a href={safeHref(s)} target="_blank" rel="noopener noreferrer">
                      {new URL(s).hostname}
                    </a>
                  </span>
                ))}
              </span>
            </>
          ) : (
            <span className="text-muted block">
              {cert.issuer}. Exam codes, dates and requirements aren&apos;t shown until this record
              is checked against the issuer&apos;s site and given a source and date.
            </span>
          )}
        </Panel>
      )}
    </span>
  );
}
