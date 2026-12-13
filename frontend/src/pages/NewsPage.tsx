import { useState } from 'react';
import { useDomains, useTopics } from '../api/kb';
import { useNews, useNewsSources, useRefreshNews, type NewsFilter } from '../api/news';
import { useUpdateSettings } from '../api/recommend';
import type { NewsItem } from '../api/types';
import { ApiError } from '../api/client';
import {
  Button,
  Card,
  CardHeader,
  Checkbox,
  EmptyState,
  Notice,
  Page,
  PageHeader,
  Select,
  Skeleton,
  TopicChip,
} from '../components/ui';
import { ago, safeHref, wordCount } from '../lib/news';

/** A Spanish story laid out for reading practice: big text, word count, and a reminder to try first. */
function ReadingPractice({ item, onClose }: { item: NewsItem; onClose: () => void }) {
  const href = safeHref(item.url);
  return (
    <Card className="border-accent">
      <p className="text-accent font-mono text-label">
        práctica de lectura · {wordCount(`${item.title} ${item.summary}`)} palabras
      </p>
      {/* Bigger text for reading practice, still the app's own font. */}
      <h2 className="mt-2 text-[24px] leading-snug font-semibold">{item.title}</h2>
      <p className="mt-3 text-[20px] leading-relaxed">{item.summary}</p>
      <p className="text-muted text-secondary mt-4">
        Read it twice before checking any word. Then say the main idea out loud in Spanish, using
        the past tense (pretérito) for what happened.
      </p>
      <div className="mt-4 flex flex-wrap items-center gap-4">
        {href && (
          <a href={href} target="_blank" rel="noopener noreferrer">
            Read the full story ({item.source_title})
          </a>
        )}
        <Button onClick={onClose}>Close</Button>
      </div>
    </Card>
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

  return (
    <Page width="wide">
      <PageHeader
        title="News"
        description="Fetched by Kindling’s backend (your browser never contacts the feeds), tagged to topics by keyword, and kept for 30 days."
      />
      <div className="grid gap-6 md:grid-cols-[minmax(0,1fr)_16rem]">
        <div className="min-w-0 space-y-4">
          <div className="flex flex-wrap items-center gap-3">
            <Select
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
            </Select>
            <Select
              value={filter.lang ?? ''}
              onChange={(e) =>
                setFilter({ ...filter, lang: (e.target.value || undefined) as NewsFilter['lang'] })
              }
              aria-label="Language"
            >
              <option value="">English and Spanish</option>
              <option value="en">English</option>
              <option value="es">Español</option>
            </Select>
          </div>

          {reading && <ReadingPractice item={reading} onClose={() => setReading(null)} />}

          {news.error && <Notice tone="danger">Couldn&apos;t load news.</Notice>}
          {news.isLoading && [0, 1, 2].map((i) => <Skeleton key={i} className="h-32 w-full" />)}
          {news.data && news.data.length === 0 && (
            <EmptyState title="No stories here yet">
              Press “Refresh now”, or wait for the hourly update.
            </EmptyState>
          )}
          <ul
            className={`space-y-3 transition-opacity ${news.isPlaceholderData ? 'opacity-60' : ''}`}
          >
            {(news.data ?? []).map((n) => {
              const href = safeHref(n.url);
              return (
                <Card as="li" key={n.id}>
                  <p className="text-muted font-mono text-label">
                    {n.source_title} · {ago(n.published_at)}
                    {n.lang === 'es' && ' · es'}
                  </p>
                  <h2 className="mt-1 font-semibold">
                    {/* Feed text is plain text and React shows it as text: nothing in it can run. */}
                    {href ? (
                      <a
                        className="text-text hover:text-accent-text no-underline"
                        href={href}
                        target="_blank"
                        rel="noopener noreferrer"
                      >
                        {n.title}
                      </a>
                    ) : (
                      n.title
                    )}
                  </h2>
                  {n.summary && <p className="text-muted text-secondary mt-1">{n.summary}</p>}
                  <div className="mt-3 flex flex-wrap items-center gap-2">
                    {n.topics.map((t) => (
                      <TopicChip key={t} id={t} label={topicTitle.get(t) ?? t} />
                    ))}
                    {n.lang === 'es' && (
                      <Button className="ml-auto" onClick={() => setReading(n)}>
                        Reading practice
                      </Button>
                    )}
                  </div>
                </Card>
              );
            })}
          </ul>
        </div>

        <aside className="space-y-4">
          <Card>
            <p className="text-muted font-mono text-label">
              last update: {sources.data?.last_refresh ? ago(sources.data.last_refresh) : 'not yet'}
            </p>
            <div className="mt-3">
              <Button
                variant="primary"
                disabled={refresh.isPending}
                onClick={() => refresh.mutate()}
              >
                {refresh.isPending ? 'Refreshing…' : 'Refresh now'}
              </Button>
            </div>
            {refresh.data && (
              <Notice tone="success" className="mt-2">
                +{refresh.data.added} new
                {Object.keys(refresh.data.errors).length > 0 &&
                  ` · ${Object.keys(refresh.data.errors).length} feed(s) failed`}
              </Notice>
            )}
            {refreshError && (
              <Notice tone="danger" className="mt-2">
                {refreshError}
              </Notice>
            )}
          </Card>
          <Card>
            <CardHeader title="Sources" />
            <ul className="mt-2">
              {(sources.data?.sources ?? []).map((s) => (
                <li key={s.id}>
                  <Checkbox
                    checked={s.enabled}
                    disabled={!s.verified || updateSettings.isPending}
                    onChange={(e) => toggleSource(s.id, e.target.checked)}
                    label={
                      <span className="flex items-baseline justify-between gap-2">
                        <span className="text-secondary">{s.title}</span>
                        <span className="text-muted font-mono text-tag">{s.lang}</span>
                      </span>
                    }
                  />
                  {!s.verified && (
                    <p className="text-muted text-label mb-2 ml-8">Not verified yet</p>
                  )}
                </li>
              ))}
            </ul>
          </Card>
        </aside>
      </div>
    </Page>
  );
}
