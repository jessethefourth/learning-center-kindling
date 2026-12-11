import { ApiError, sendJson } from './client';

/** Ask the backend for a backup and hand it to the browser as a file download. */
export async function downloadBackup(passphrase: string | null): Promise<void> {
  const response = await fetch('/api/export', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify(passphrase ? { passphrase } : {}),
  });
  if (!response.ok) throw new ApiError(response.status, `Export failed (${response.status})`);
  const disposition = response.headers.get('Content-Disposition') ?? '';
  const name = /filename="([^"]+)"/.exec(disposition)?.[1] ?? 'kindling-backup.json';
  const url = URL.createObjectURL(await response.blob());
  const a = document.createElement('a');
  a.href = url;
  a.download = name;
  a.click();
  URL.revokeObjectURL(url);
}

export type RestoreCounts = Record<string, number>;

/** Send a backup file's contents to the backend to replace all progress. */
export async function restoreBackup(text: string, passphrase: string | null) {
  let backup: unknown;
  try {
    backup = JSON.parse(text);
  } catch (e) {
    throw new Error('That file isn’t valid JSON, so it can’t be a Kindling backup.', { cause: e });
  }
  try {
    return await sendJson<RestoreCounts>('POST', '/import', {
      backup,
      confirm: true,
      ...(passphrase ? { passphrase } : {}),
    });
  } catch (e) {
    if (e instanceof ApiError && e.status === 422) {
      throw new Error(
        'The backup was refused: wrong passphrase, or the file was changed or invalid.',
        { cause: e },
      );
    }
    if (e instanceof ApiError && e.status === 413) {
      throw new Error('That file is too large.', { cause: e });
    }
    throw e;
  }
}
