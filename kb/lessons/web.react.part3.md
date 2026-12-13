---
id: lesson.web_react.part3
topic: web.react
part: 3
title: "Server data and pages: TanStack Query and routing"
est_minutes: 40
sources:
  - https://tanstack.com/query/latest/docs/framework/react/guides/important-defaults
  - https://tanstack.com/query/latest/docs/framework/react/guides/query-invalidation
---

## Learn
Parts 1 and 2 covered what a component shows and what it remembers. Real screens also need data
from a server, and an app needs more than one page. Kindling uses two libraries for this:
**TanStack Query** (server data) and **React Router** (pages).

### Server state is different from UI state
`useState` is for things only this screen knows (which radio is ticked). Data that lives on the
backend, such as your progress, is **server state**: it can change elsewhere, it takes time to arrive,
and the request can fail. TanStack Query handles that: fetching, **caching** (keeping a copy so the
next screen shows it instantly), retrying, and refreshing.

### useQuery: reading
```ts
export const useProgress = () =>
  useQuery({ queryKey: ['progress'], queryFn: () => getJson<ProgressMap>('/progress') });
```
(from `frontend/src/api/progress.ts`)
- **queryKey** is the cache label. Any component that asks for `['progress']` shares one cached answer
  and one network request.
- **queryFn** is the function that fetches. Kindling's `getJson` (`src/api/client.ts`) calls
  `fetch('/api/...')` and throws an `ApiError` if the status isn't OK.
- The hook returns an object with `data` (undefined until it arrives), `error`, `isPending` and more.

Every screen must handle **three states**: loading, error and success. Kindling's components follow
the same pattern: error first, then "no data yet", then the real content.

### useMutation and invalidation: writing
A **mutation** changes data on the server (PUT, POST, DELETE). After it succeeds, the cached copies are
out of date. Kindling **invalidates** them: it marks every query whose key starts with `['progress']`
as stale, and TanStack Query re-fetches the ones on screen.
```ts
export function useSetState(id: string) {
  const refresh = useRefreshProgress(); // qc.invalidateQueries({ queryKey: ['progress'] })
  return useMutation({
    mutationFn: (state: ManualState) =>
      sendJson<TopicProgress>('PUT', `/progress/${encodeURIComponent(id)}`, { state }),
    onSuccess: refresh,
  });
}
```
Keys match by **prefix**: invalidating `['progress']` also refreshes `['progress', 'net.subnetting']`.
The reverse is not true.

**Analogy (kitchen):** the cache is the prep that's already on the line. Orders (components) take
from it instead of going to the walk-in every time. When a delivery changes the stock (a mutation), the
chef calls "86 the old prep" (invalidate), and the line re-preps fresh.

### Defaults Kindling changes
Out of the box, TanStack Query treats cached data as stale right away, retries a failed query 3 times
with growing delays, and re-fetches stale data when you return to the browser window. Kindling's
`frontend/src/main.tsx` sets `retry: 1` and `refetchOnWindowFocus: false`: on a single-user app
talking to its own local backend, a long retry loop only delays the "backend offline" message.
Lesson and quiz files get `staleTime: 5 * 60 * 1000` (5 minutes) in `src/api/learn.ts`, because
they only change when the backend restarts.

### Routing: one app, many addresses
A **single-page app** loads once, then swaps screens without reloading. React Router maps each address
to a page component; Kindling's map is in `frontend/src/App.tsx`:
```tsx
<Route path="/topics/:id" element={<TopicPage />} />
```
`:id` is a **URL parameter**. Inside `TopicPage`, `const { id = '' } = useParams();` reads it. The
page also keeps the lesson part in the address (`?part=2`) with `useSearchParams`, so a part can be
bookmarked and the Back button works. Putting state in the URL is a good choice whenever someone
might want to share, bookmark or go back to it.

### StrictMode
`main.tsx` wraps the app in `<StrictMode>`. In development only, React deliberately runs some code
twice (for example effects run, clean up, then run again) to expose bugs from impure components.
If you see a request twice in the dev tools while using `make web`, that's why.

## Example: the topic page
Trace what happens when you click a prerequisite chip for `net.subnetting`:
1. `TopicChip` is a `Link` to `/topics/net.subnetting`. React Router changes the address with no reload.
2. `App.tsx` matches `/topics/:id` and renders `TopicPage`.
3. `TopicPage` reads `id` with `useParams` and `?part` through `partFromSearch` (`src/lib/lessons.ts`),
   which turns anything odd ("abc", "0", "999") into a safe part number.
4. It calls `useTopic(id)`, `useContentIndex()` and `useLesson('topic', id, hasLesson, part)`. The
   lesson query has `enabled: hasLesson`, so it doesn't fire for topics without a lesson.
5. Rendering: if `detail.error`, a "No topic with that id" or "Couldn't load" notice; if no
   `detail.data` yet, a skeleton (grey placeholder); otherwise the full page.
6. You mark the topic "practiced". `useSetState` sends a PUT, then invalidates `['progress']`, so the
   progress panel, the graph colors and the progress page all update without a reload.

## Practice
1. Should "which tab is open in the settings form" live in `useState` or in TanStack Query?
2. Two components both call `useProgress()` on one screen. How many network requests are made?
3. After a quiz is submitted, the Today page should show new review cards. What does the mutation's
   `onSuccess` need to do?
4. Will invalidating `['progress', 'net.osi_tcpip']` refresh the query with key `['progress']`?
5. In `/topics/:id`, which hook reads `id`?
6. Name the three states every data-driven screen must handle.

*Answers:* `useState` (it's UI state; or the URL if it should be bookmarkable), not server state ·
one: they share the cache entry for `['progress']` · invalidate the query keys that hold review
cards so they're re-fetched · no, matching goes by prefix, so only keys starting with
`['progress', 'net.osi_tcpip']` · `useParams` · loading, error, success (data).

## Apply it
Run `make api` and `make web`, open Kindling in Firefox or Chromium, and open the developer tools'
**Network** tab filtered to `api`. Open a topic page and watch which `/api/...` requests fire. Then
change the topic's state in the progress panel and watch the PUT followed by fresh `GET /api/progress`
requests: that's invalidation. Finally stop `make api` and reload: confirm you see the error notice and
the sidebar's "backend offline", which is the error branch doing its job.

## Bridges
This is the front half of the API that `web.fastapi` builds: each `getJson('/progress')` meets a FastAPI
route on 127.0.0.1:8000. Watching requests in the Network tab is the same skill as reading HTTP in a
proxy or packet capture for `net.ports_protocols` and web security testing. Routing with `/topics/:id`
also shows why the backend must validate ids: anyone can type any address.

## Summary
- Server state (from the backend) belongs in TanStack Query; UI-only state belongs in `useState` or the URL.
- `useQuery` caches by `queryKey`; components with the same key share one cached answer.
- `useMutation` writes; `invalidateQueries` (prefix match) marks old copies stale so they re-fetch.
- Handle loading, error and success on every data-driven screen.
- React Router maps addresses to pages; `useParams` reads `:id`, `useSearchParams` reads `?part=`.
