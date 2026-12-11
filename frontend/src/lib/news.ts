/** Only let the browser follow http(s) links from feeds (the backend already checks; this is a second lock). */
export function safeHref(url: string): string | undefined {
  try {
    const u = new URL(url);
    return u.protocol === 'https:' || u.protocol === 'http:' ? u.href : undefined;
  } catch {
    return undefined;
  }
}

/** "3 h ago", "2 d ago", or a date. */
export function ago(iso: string | null, now: Date = new Date()): string {
  if (!iso) return '';
  const mins = Math.round((now.getTime() - new Date(iso).getTime()) / 60000);
  if (mins < 60) return `${Math.max(mins, 0)} min ago`;
  if (mins < 48 * 60) return `${Math.round(mins / 60)} h ago`;
  if (mins < 30 * 24 * 60) return `${Math.round(mins / 1440)} d ago`;
  return new Date(iso).toLocaleDateString();
}

/** Word count, for the Spanish reading-practice view. */
export const wordCount = (text: string) => text.split(/\s+/).filter(Boolean).length;
