/** The characters an English keyboard makes hard to type in Spanish. */
export const SPANISH_CHARS = ['á', 'é', 'í', 'ó', 'ú', 'ñ', 'ü', '¿', '¡'] as const;

/**
 * Put `ch` where the cursor is (replacing any selected text) and say where the cursor goes next.
 * A pure function, so the accent bar's behavior is easy to test.
 */
export function insertAt(
  text: string,
  start: number | null,
  end: number | null,
  ch: string,
): { text: string; cursor: number } {
  const s = Math.min(Math.max(start ?? text.length, 0), text.length);
  const e = Math.min(Math.max(end ?? s, s), text.length);
  return { text: text.slice(0, s) + ch + text.slice(e), cursor: s + ch.length };
}

/** Spanish topics get the accent bar in their quizzes. */
export const isSpanishTopic = (topicId: string | null | undefined) =>
  !!topicId && topicId.startsWith('es.');
