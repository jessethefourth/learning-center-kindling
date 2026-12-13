import type { Grade } from '../api/types';

/** The four review grades, shared by quiz cards and phrase cards. */
export const GRADES: { grade: Grade; label: string; help: string }[] = [
  { grade: 'again', label: 'Again', help: 'Didn’t know it' },
  { grade: 'hard', label: 'Hard', help: 'Got it, with effort' },
  { grade: 'good', label: 'Good', help: 'Got it' },
  { grade: 'easy', label: 'Easy', help: 'Too easy' },
];

/** Same rule as the server's short answers: ignore case and extra spaces, but accents count. */
export const sameAnswer = (a: string, b: string) => {
  const norm = (s: string) => s.trim().replace(/\s+/g, ' ').toLocaleLowerCase('es');
  return norm(a) === norm(b);
};
