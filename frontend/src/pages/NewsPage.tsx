import { useState } from 'react';
import { Link } from 'react-router';
import { useDomains, useTopics } from '../api/kb';
import { useNews, useNewsSources, useRefreshNews, type NewsFilter } from '../api/news';
import { useUpdateSettings } from '../api/recommend';
import type { NewsItem } from '../api/types';
import { ApiError } from '../api/client';
import { ago, safeHref, wordCount } from '../lib/news';

/** A Spanish story laid out for reading practice: big text, word count, and a reminder to try first. */
function ReadingPractice({ item, onClose }: { item: NewsItem; onClose: () => void }) {
  const href = safeHref(item.url);
  return (
    <section className="rounded border-2 border-orange-400/70 p-5">
      <p className="text-xs tracking-wide text-orange-700 uppercase dark:text-orange-400">
        Práctica de lectura · {wordCount(`${item.title} ${item.summary}`)} palabras
      </p>
      <h2 className="mt-2 font-serif text-2xl leading-snug">{item.title}</h2>
      <p className="mt-3 font-serif text-xl leading-relaxed">{item.summary}</p>
      <p className="mt-4 text-sm text-neutral-600 dark:text-neutral-400">
        Read it twice before checking any word. Then say the main idea out loud in Spanish, using
        the past tense (pretérito) for what happened.
      </p>
      <div className="mt-3 flex gap-4 text-sm">
        {href && (
          <a className="underline" href={href} target="_blank" rel="noopener noreferrer">
            Read the full story ({item.source_title})
          </a>
        )}
        <button className="underline" onClick={onClose}>
          Close
        </button>
      </div>
    </section>
  );
}

export default function NewsPage() {
  const [filter, setFilter] = useState<NewsFilter>({});
  const [reading, setReading] = useState<NewsItem | null>(null);
  const news = useNews(filter);
  const sources = useNewsSources();
  const refresh = useRefreshNews();
  const updateSettings = useUpdateSettings();
  const domains = useDomains();
  const topics = useTopics();
  const topicTitle = new Map((topics.data ?? []).map((t) => [t.id, t.title]));

  const toggleSource = (id: string, enabled: boolean) => {
    const disabled = (sources.data?.sources ?? [])
      .filter((s) => (s.id === id ? !enabled : !s.enabled))
      .map((s) => s.id);
    updateSettings.mutate(
      { disabled_feeds: disabled },
      { onSuccess: () => void sources.refetch() },
    );
  };

  const refreshError =
    refresh.error instanceof ApiError && refresh.error.status === 429
      ? 'Refreshed less than 5 minutes ago. Try again shortly.'
      : refresh.error
        ? 'Refresh failed.'
        : null;

  const select =
    'rounded border border-neutral-300 bg-transparent p-1 text-sm dark:border-neutral-700';

  return (
    <div className="mx-auto grid max-w-6xl gap-6 p-6 md:grid-cols-[1fr_16rem]">
      <article>
        <h1 className="text-2xl font-bold">News</h1>
        <p className="mt-1 text-sm text-neutral-500">
          Fetched by Kindling&apos;s backend (your browser never contacts the feeds), tagged to
          topics by keyword, and kept for 30 days.
        </p>
        <div className="mt-3 flex flex-wrap items-center gap-3">
          <select
            className={select}
            value={filter.field ?? ''}
            onChange={(e) => setFilter({ ...filter, field: e.target.value || undefined })}
            aria-label="Field"
          >
            <option value="">All fields</option>
            {(domains.data ?? []).map((d) => (
              <option key={d.id} value={d.id}>
                {d.title}
              </option>
            ))}
          </select>
          <select
            className={select}
            value={filter.lang ?? ''}
            onChange={(e) =>
              setFilter({ ...filter, lang: (e.target.value || undefined) as NewsFilter['lang'] })
            }
            aria-label="Language"
          >
            <option value="">English and Spanish</option>
            <option value="en">English</option>
            <option value="es">Español</option>
          </select>
        </div>

        {reading && (
          <div className="mt-4">
            <ReadingPractice item={reading} onClose={() => setReading(null)} />
          </div>
        )}

        {news.error && <p className="mt-4 text-red-600">Couldn&apos;t load news.</p>}
        {news.data && news.data.length === 0 && (
          <p className="mt-6 text-sm text-neutral-500">
            No stories here yet. Press “Refresh now”, or wait for the hourly update.
          </p>
        )}
        <ul className="mt-4 space-y-3">
          {(news.data ?? []).map((n) => {
            const href = safeHref(n.url);
            return (
              <li
                key={n.id}
                className="rounded border border-neutral-200 p-3 dark:border-neutral-800"
              >
                <p className="text-xs text-neutral-500">
                  {n.source_title} · {ago(n.published_at)} {n.lang === 'es' && '· ES'}
                </p>
                <h2 className="mt-1 font-medium">
                  {/* Feed text is plain text and React shows it as text: nothing in it can run. */}
                  {href ? (
                    <a className="underline" href={href} target="_blank" rel="noopener noreferrer">
                      {n.title}
                    </a>
                  ) : (
                    n.title
                  )}
                </h2>
                {n.summary && (
                  <p className="mt-1 text-sm text-neutral-700 dark:text-neutral-300">{n.summary}</p>
                )}
                <div className="mt-2 flex flex-wrap items-center gap-2">
                  {n.topics.map((t) => (
                    <Link
                      key={t}
                      to={`/topics/${encodeURIComponent(t)}`}
                      className="rounded bg-neutral-200 px-1.5 py-0.5 text-xs dark:bg-neutral-800"
                    >
                      {topicTitle.get(t) ?? t}
                    </Link>
                  ))}
                  {n.lang === 'es' && (
                    <button className="ml-auto text-xs underline" onClick={() => setReading(n)}>
                      Reading practice
                    </button>
                  )}
                </div>
              </li>
            );
          })}
        </ul>
      </article>

      <aside className="space-y-3">
        <section className="rounded border border-neutral-200 p-3 text-sm dark:border-neutral-800">
          <p>
            Last update: {sources.data?.last_refresh ? ago(sources.data.last_refresh) : 'not yet'}
          </p>
          <button
            disabled={refresh.isPending}
            onClick={() => refresh.mutate()}
            className="mt-2 rounded bg-neutral-900 px-3 py-1 text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
          >
            {refresh.isPending ? 'Refreshing…' : 'Refresh now'}
          </button>
          {refresh.data && (
            <p className="mt-1 text-xs">
              +{refresh.data.added} new
              {Object.keys(refresh.data.errors).length > 0 &&
                ` · ${Object.keys(refresh.data.errors).length} feed(s) failed`}
            </p>
          )}
          {refreshError && <p className="mt-1 text-xs text-red-600">{refreshError}</p>}
        </section>
        <section className="rounded border border-neutral-200 p-3 text-sm dark:border-neutral-800">
          <h2 className="font-semibold">Sources</h2>
          <ul className="mt-2 space-y-1">
            {(sources.data?.sources ?? []).map((s) => (
              <li key={s.id}>
                <label className="flex items-center gap-2">
                  <input
                    type="checkbox"
                    checked={s.enabled}
                    disabled={!s.verified || updateSettings.isPending}
                    onChange={(e) => toggleSource(s.id, e.target.checked)}
                  />
                  <span className="flex-1">{s.title}</span>
                  <span className="text-xs text-neutral-500 uppercase">{s.lang}</span>
                </label>
                {!s.verified && <p className="pl-6 text-xs text-neutral-500">Not verified yet</p>}
              </li>
            ))}
          </ul>
        </section>
      </aside>
    </div>
  );
}
