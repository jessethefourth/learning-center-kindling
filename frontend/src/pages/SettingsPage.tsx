import { useQueryClient } from '@tanstack/react-query';
import { useEffect, useState } from 'react';
import { Link } from 'react-router';
import { downloadBackup, restoreBackup } from '../api/backup';
import { useCourses } from '../api/courses';
import { useRecommendations, useSettings, useUpdateSettings } from '../api/recommend';
import WeightSliders from '../components/WeightSliders';
import { courseHref } from '../lib/courses';
import {
  Button,
  Card,
  CardHeader,
  Input,
  Notice,
  Page,
  PageHeader,
  Skeleton,
} from '../components/ui';

function TimeBudget() {
  const settings = useSettings();
  const update = useUpdateSettings();
  const [hours, setHours] = useState<number>(8);
  const [session, setSession] = useState<number>(30);
  useEffect(() => {
    if (settings.data?.weekly_hours) setHours(Number(settings.data.weekly_hours));
    if (settings.data?.session_minutes) setSession(Number(settings.data.session_minutes));
  }, [settings.data]);
  return (
    <Card>
      <CardHeader title="Your time" />
      <form
        className="mt-3 flex flex-wrap items-end gap-4"
        onSubmit={(e) => {
          e.preventDefault();
          update.mutate({ weekly_hours: hours, session_minutes: session });
        }}
      >
        <label className="text-secondary flex flex-col gap-1">
          Hours per week
          <Input
            type="number"
            min={1}
            max={80}
            step={0.5}
            className="w-24 font-mono"
            value={hours}
            onChange={(e) => setHours(Number(e.target.value))}
          />
        </label>
        <label className="text-secondary flex flex-col gap-1">
          Usual session (minutes)
          <Input
            type="number"
            min={5}
            max={480}
            className="w-24 font-mono"
            value={session}
            onChange={(e) => setSession(Number(e.target.value))}
          />
        </label>
        <Button type="submit" variant="primary">
          Save
        </Button>
        {update.isSuccess && <Notice tone="success">Saved.</Notice>}
        {update.isError && <Notice tone="danger">Couldn’t save.</Notice>}
      </form>
    </Card>
  );
}

function BackupBox() {
  const qc = useQueryClient();
  const [exportPass, setExportPass] = useState('');
  const [importPass, setImportPass] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const doExport = async () => {
    if (exportPass && exportPass.length < 12) {
      setMessage({
        ok: false,
        text: 'Use at least 12 characters, or leave it empty for no encryption.',
      });
      return;
    }
    setBusy(true);
    try {
      await downloadBackup(exportPass || null);
      setMessage({ ok: true, text: 'Backup downloaded. Keep it somewhere safe.' });
    } catch {
      setMessage({ ok: false, text: 'Export failed.' });
    } finally {
      setBusy(false);
    }
  };

  const doImport = async () => {
    if (!file) return;
    if (!window.confirm('Restoring replaces ALL current progress with the backup. Continue?'))
      return;
    setBusy(true);
    try {
      const counts = await restoreBackup(await file.text(), importPass || null);
      setMessage({
        ok: true,
        text: `Restored ${counts.mastery} topic states, ${counts.activity} log entries, ${counts.review_card} review cards.`,
      });
      await qc.invalidateQueries();
    } catch (e) {
      setMessage({ ok: false, text: e instanceof Error ? e.message : 'Restore failed.' });
    } finally {
      setBusy(false);
    }
  };

  return (
    <Card>
      <CardHeader title="Backup and restore" />
      <p className="text-muted text-secondary mt-1">
        Your progress (topic states, log, review cards and settings) as one file. With a passphrase
        the file is encrypted: without the passphrase it can&apos;t be read or restored, and
        there&apos;s no way to recover a forgotten one.
      </p>
      <div className="mt-4 grid gap-6 md:grid-cols-2">
        <div className="space-y-2">
          <p className="font-semibold">Export</p>
          <Input
            type="password"
            autoComplete="new-password"
            placeholder="Passphrase (optional, 12+ characters)"
            aria-label="Export passphrase"
            className="w-full"
            value={exportPass}
            onChange={(e) => setExportPass(e.target.value)}
          />
          <Button variant="primary" disabled={busy} onClick={doExport}>
            Download backup
          </Button>
        </div>
        <div className="space-y-2">
          <p className="font-semibold">Restore</p>
          <input
            type="file"
            accept="application/json,.json"
            onChange={(e) => setFile(e.target.files?.[0] ?? null)}
            aria-label="Backup file"
            className="text-secondary file:rounded-button file:border-accent file:text-accent-text block min-h-11 w-full file:mr-3 file:min-h-11 file:border-2 file:bg-transparent file:px-4 file:font-bold"
          />
          <Input
            type="password"
            autoComplete="off"
            placeholder="Passphrase (if the backup is encrypted)"
            aria-label="Restore passphrase"
            className="w-full"
            value={importPass}
            onChange={(e) => setImportPass(e.target.value)}
          />
          {/* Destructive, so it stays a quiet outlined button, and asks to confirm. */}
          <Button disabled={busy || !file} onClick={doImport}>
            Restore from file
          </Button>
        </div>
      </div>
      {message && (
        <Notice tone={message.ok ? 'success' : 'danger'} className="mt-3">
          {message.text}
        </Notice>
      )}
      <p className="text-muted text-label mt-4">
        From a terminal: <code>make backup</code>, <code>make backup-encrypted</code>,{' '}
        <code>make restore FILE=…</code>
      </p>
    </Card>
  );
}

/** Outside courses (e.g. Assimil): where to find them and whether they show on Today. */
function CoursesBox() {
  const courses = useCourses();
  if (!courses.data || courses.data.length === 0) return null;
  return (
    <Card>
      <CardHeader title="Courses" />
      <ul className="mt-1">
        {courses.data.map((c) => (
          <li key={c.id} className="flex min-h-11 flex-wrap items-center justify-between gap-2">
            <Link to={courseHref(c.id)}>{c.title}</Link>
            <span className="text-muted font-mono text-label">
              {c.passive_done}/{c.lessons} · {c.on_today ? 'on Today' : 'hidden from Today'}
            </span>
          </li>
        ))}
      </ul>
      <p className="text-muted text-secondary mt-1">
        Open a course to tick lessons or show or hide it on Today.
      </p>
    </Card>
  );
}

export default function SettingsPage() {
  const recs = useRecommendations(1);
  return (
    <Page width="narrow">
      <PageHeader title="Settings" />
      <div className="space-y-4">
        <TimeBudget />
        {recs.data ? (
          <WeightSliders saved={recs.data.weights} />
        ) : (
          <Skeleton className="h-96 w-full" />
        )}
        <CoursesBox />
        <Card>
          <CardHeader title="News sources" />
          <p className="text-secondary mt-1">
            Turn feeds on or off on the <Link to="/news">News</Link> page.
          </p>
        </Card>
        <BackupBox />
      </div>
    </Page>
  );
}
