import { useQueryClient } from '@tanstack/react-query';
import { useEffect, useState } from 'react';
import { Link } from 'react-router';
import { downloadBackup, restoreBackup } from '../api/backup';
import { useRecommendations, useSettings, useUpdateSettings } from '../api/recommend';
import WeightSliders from '../components/WeightSliders';

function TimeBudget() {
  const settings = useSettings();
  const update = useUpdateSettings();
  const [hours, setHours] = useState<number>(8);
  const [session, setSession] = useState<number>(30);
  useEffect(() => {
    if (settings.data?.weekly_hours) setHours(Number(settings.data.weekly_hours));
    if (settings.data?.session_minutes) setSession(Number(settings.data.session_minutes));
  }, [settings.data]);
  const input =
    'w-24 rounded border border-neutral-300 bg-transparent p-1 text-sm dark:border-neutral-700';
  return (
    <section className="rounded border border-neutral-200 p-4 dark:border-neutral-800">
      <h2 className="font-semibold">Your time</h2>
      <form
        className="mt-2 flex flex-wrap items-end gap-4 text-sm"
        onSubmit={(e) => {
          e.preventDefault();
          update.mutate({ weekly_hours: hours, session_minutes: session });
        }}
      >
        <label className="flex flex-col gap-1">
          Hours per week
          <input
            type="number"
            min={1}
            max={80}
            step={0.5}
            className={input}
            value={hours}
            onChange={(e) => setHours(Number(e.target.value))}
          />
        </label>
        <label className="flex flex-col gap-1">
          Usual session (minutes)
          <input
            type="number"
            min={5}
            max={480}
            className={input}
            value={session}
            onChange={(e) => setSession(Number(e.target.value))}
          />
        </label>
        <button className="rounded bg-neutral-900 px-3 py-1 text-white dark:bg-white dark:text-neutral-900">
          Save
        </button>
        {update.isSuccess && <span className="text-green-700 dark:text-green-400">Saved.</span>}
        {update.isError && <span className="text-red-600">Couldn’t save.</span>}
      </form>
    </section>
  );
}

function BackupBox() {
  const qc = useQueryClient();
  const [exportPass, setExportPass] = useState('');
  const [importPass, setImportPass] = useState('');
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState<{ ok: boolean; text: string } | null>(null);
  const [busy, setBusy] = useState(false);
  const input =
    'w-full rounded border border-neutral-300 bg-transparent p-1 text-sm dark:border-neutral-700';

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
    <section className="rounded border border-neutral-200 p-4 dark:border-neutral-800">
      <h2 className="font-semibold">Backup and restore</h2>
      <p className="mt-1 text-xs text-neutral-500">
        Your progress (topic states, log, review cards and settings) as one file. With a passphrase
        the file is encrypted: without the passphrase it can&apos;t be read or restored, and
        there&apos;s no way to recover a forgotten one.
      </p>
      <div className="mt-3 grid gap-4 md:grid-cols-2">
        <div className="space-y-2 text-sm">
          <p className="font-medium">Export</p>
          <input
            type="password"
            autoComplete="new-password"
            placeholder="Passphrase (optional, 12+ characters)"
            className={input}
            value={exportPass}
            onChange={(e) => setExportPass(e.target.value)}
          />
          <button
            disabled={busy}
            onClick={doExport}
            className="rounded bg-neutral-900 px-3 py-1 text-white disabled:opacity-50 dark:bg-white dark:text-neutral-900"
          >
            Download backup
          </button>
        </div>
        <div className="space-y-2 text-sm">
          <p className="font-medium">Restore</p>
          <input
            type="file"
            accept="application/json,.json"
            onChange={(e) => setFile(e.target.files?.[0] ?? null)}
            className="text-sm"
          />
          <input
            type="password"
            autoComplete="off"
            placeholder="Passphrase (if the backup is encrypted)"
            className={input}
            value={importPass}
            onChange={(e) => setImportPass(e.target.value)}
          />
          <button
            disabled={busy || !file}
            onClick={doImport}
            className="rounded border border-red-600 px-3 py-1 text-red-700 disabled:opacity-50 dark:text-red-400"
          >
            Restore from file
          </button>
        </div>
      </div>
      {message && (
        <p
          className={`mt-3 text-sm ${message.ok ? 'text-green-700 dark:text-green-400' : 'text-red-600'}`}
        >
          {message.text}
        </p>
      )}
      <p className="mt-3 text-xs text-neutral-500">
        From a terminal: <code>make backup</code>, <code>make backup-encrypted</code>,{' '}
        <code>make restore FILE=…</code>
      </p>
    </section>
  );
}

export default function SettingsPage() {
  const recs = useRecommendations(1);
  return (
    <article className="mx-auto max-w-3xl space-y-4 p-6">
      <h1 className="text-2xl font-bold">Settings</h1>
      <TimeBudget />
      {recs.data && <WeightSliders saved={recs.data.weights} />}
      <section className="rounded border border-neutral-200 p-4 text-sm dark:border-neutral-800">
        <h2 className="font-semibold">News sources</h2>
        <p className="mt-1">
          Turn feeds on or off on the{' '}
          <Link className="underline" to="/news">
            News
          </Link>{' '}
          page.
        </p>
      </section>
      <BackupBox />
    </article>
  );
}
