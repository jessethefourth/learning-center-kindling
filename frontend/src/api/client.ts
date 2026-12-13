/** Small wrapper around fetch for our own backend (same origin, under /api). */
export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
  ) {
    super(message);
  }
}

export async function getJson<T>(path: string): Promise<T> {
  const response = await fetch(`/api${path}`, { headers: { Accept: 'application/json' } });
  if (!response.ok) {
    throw new ApiError(response.status, `Request failed (${response.status})`);
  }
  if (response.status === 204) return undefined as T; // "done, nothing to send back"
  return (await response.json()) as T;
}

/**
 * Send a change (PUT/POST/DELETE) to the backend as JSON. The backend refuses writes that aren't JSON
 * (that's part of its defense against other websites forging requests), so this always sets
 * Content-Type: application/json.
 */
export async function sendJson<T>(
  method: 'POST' | 'PUT' | 'DELETE',
  path: string,
  body: unknown,
): Promise<T> {
  const response = await fetch(`/api${path}`, {
    method,
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    throw new ApiError(response.status, `Request failed (${response.status})`);
  }
  if (response.status === 204) return undefined as T; // done, nothing to send back
  return (await response.json()) as T;
}
