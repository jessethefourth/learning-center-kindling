import { useRef, useState } from 'react';
import { ApiError } from '../api/client';
import { useAddPhrase, useDeletePhrase, useEditPhrase, usePhrases } from '../api/phrases';
import type { Phrase, PhraseInput } from '../api/types';
import AccentBar from '../components/AccentBar';
import {
  Button,
  ButtonLink,
  Card,
  EmptyState,
  Input,
  Notice,
  Page,
  PageHeader,
  PageSkeleton,
  SectionTitle,
  Tag,
} from '../components/ui';

const EMPTY: PhraseInput = { front: '', back: '', note: '', source: '' };

function errorText(e: unknown): string {
  if (e instanceof ApiError && e.status === 409) return 'You already have this phrase.';
  if (e instanceof ApiError && e.status === 422)
    return 'Check the text: 1–200 characters, on one line.';
  return 'That didn’t save. Try again.';
}

/** The form for adding or editing a card. Your text is shown back only as plain text. */
function PhraseForm({
  initial,
  submitLabel,
  busy,
  onSubmit,
  onCancel,
}: {
  initial: PhraseInput;
  submitLabel: string;
  busy: boolean;
  onSubmit: (p: PhraseInput) => Promise<unknown>;
  onCancel?: () => void;
}) {
  const [p, setP] = useState<PhraseInput>(initial);
  const [error, setError] = useState<string | null>(null);
  const backBox = useRef<HTMLInputElement>(null);
  const set = (k: keyof PhraseInput) => (v: string) => setP({ ...p, [k]: v });
  const ok = p.front.trim() !== '' && p.back.trim() !== '';
  return (
    <form
      className="space-y-3"
      onSubmit={async (e) => {
        e.preventDefault();
        try {
          await onSubmit({
            front: p.front,
            back: p.back,
            note: p.note?.trim() || undefined,
            source: p.source?.trim() || undefined,
          });
          setError(null);
          if (!onCancel) setP(EMPTY);
        } catch (err) {
          setError(errorText(err));
        }
      }}
    >
      <label className="flex flex-col gap-1">
        <span className="text-secondary">Front: the cue (usually English)</span>
        <Input maxLength={200} value={p.front} onChange={(e) => set('front')(e.target.value)} />
      </label>
      <div>
        <label className="flex flex-col gap-1">
          <span className="text-secondary">Back: the Spanish</span>
          <Input
            ref={backBox}
            maxLength={200}
            lang="es"
            value={p.back}
            onChange={(e) => set('back')(e.target.value)}
          />
        </label>
        <AccentBar target={backBox} value={p.back} onChange={set('back')} />
      </div>
      <div className="grid gap-3 sm:grid-cols-2">
        <label className="flex flex-col gap-1">
          <span className="text-secondary">Note (optional)</span>
          <Input
            maxLength={500}
            value={p.note ?? ''}
            onChange={(e) => set('note')(e.target.value)}
          />
        </label>
        <label className="flex flex-col gap-1">
          <span className="text-secondary">Where from (optional, e.g. Assimil L23)</span>
          <Input
            maxLength={60}
            value={p.source ?? ''}
            onChange={(e) => set('source')(e.target.value)}
          />
        </label>
      </div>
      <div className="flex flex-wrap gap-2">
        <Button type="submit" variant="primary" disabled={!ok || busy}>
          {submitLabel}
        </Button>
        {onCancel && <Button onClick={onCancel}>Cancel</Button>}
      </div>
      {error && <Notice tone="danger">{error}</Notice>}
    </form>
  );
}

function PhraseRow({ p }: { p: Phrase }) {
  const [editing, setEditing] = useState(false);
  const edit = useEditPhrase();
  const del = useDeletePhrase();
  if (editing)
    return (
      <li className="border-border border-b py-3 last:border-b-0">
        <PhraseForm
          initial={{ front: p.front, back: p.back, note: p.note ?? '', source: p.source ?? '' }}
          submitLabel="Save"
          busy={edit.isPending}
          onSubmit={(v) => edit.mutateAsync({ id: p.id, ...v }).then(() => setEditing(false))}
          onCancel={() => setEditing(false)}
        />
      </li>
    );
  return (
    <li className="border-border flex flex-wrap items-center justify-between gap-2 border-b py-3 last:border-b-0">
      <div className="min-w-0 flex-1">
        <p>{p.front}</p>
        <p lang="es" className="font-semibold">
          {p.back}
        </p>
        {(p.note || p.source) && (
          <p className="text-muted text-secondary">
            {p.note}
            {p.note && p.source && ' · '}
            {p.source && <Tag tone="muted">{p.source}</Tag>}
          </p>
        )}
      </div>
      <div className="flex gap-2">
        <Button onClick={() => setEditing(true)}>Edit</Button>
        <Button
          disabled={del.isPending}
          onClick={() => {
            if (window.confirm(`Delete “${p.front}”?`)) del.mutate(p.id);
          }}
        >
          Delete
        </Button>
      </div>
    </li>
  );
}

/** Your own phrase cards: things you want to be able to say, reviewed with spaced repetition. */
export default function PhrasesPage() {
  const [q, setQ] = useState('');
  const list = usePhrases(q.trim());
  const add = useAddPhrase();

  return (
    <Page width="narrow">
      <PageHeader
        eyebrow="spanish"
        title="Your phrases"
        description="Type in phrases you want to keep, from Assimil, a lesson or real life. Each one comes back for review, spaced out over days and weeks."
        actions={
          list.data && list.data.due > 0 ? (
            <ButtonLink to="/reviews?tab=phrases" variant="primary">
              Review {list.data.due} due
            </ButtonLink>
          ) : undefined
        }
      />
      <Card>
        <PhraseForm
          initial={EMPTY}
          submitLabel="Add phrase"
          busy={add.isPending}
          onSubmit={(p) => add.mutateAsync(p)}
        />
      </Card>

      <section className="mt-8">
        <SectionTitle>All phrases{list.data ? ` (${list.data.total})` : ''}</SectionTitle>
        <Input
          type="search"
          maxLength={100}
          className="mb-3 w-full"
          placeholder="Search"
          aria-label="Search your phrases"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        {list.error && <Notice tone="danger">Couldn’t load your phrases.</Notice>}
        {!list.data && !list.error && <PageSkeleton rows={1} />}
        {list.data && list.data.items.length === 0 && (
          <EmptyState title={q ? 'No matches.' : 'No phrases yet.'}>
            {q
              ? 'Try another word.'
              : 'Add one above, or open a Spanish lesson and add its suggested phrases.'}
          </EmptyState>
        )}
        {list.data && list.data.items.length > 0 && (
          <Card>
            <ul>
              {list.data.items.map((p) => (
                <PhraseRow key={p.id} p={p} />
              ))}
            </ul>
          </Card>
        )}
      </section>
    </Page>
  );
}
