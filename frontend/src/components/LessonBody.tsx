import type { Lesson } from '../api/types';

/**
 * Shows a lesson's HTML.
 *
 * SECURITY (docs/SECURITY.md baseline #7): this is the app's ONLY use of
 * dangerouslySetInnerHTML. The HTML comes from our own backend, which renders lesson markdown
 * with raw HTML turned off and then runs it through the nh3 sanitizer (an allow-list of plain
 * formatting tags, http/https/mailto links only). Never pass anything else to this component.
 */
export default function LessonBody({ lesson }: { lesson: Lesson }) {
  return (
    <div>
      <p className="text-muted font-mono text-label">~{lesson.est_minutes} min</p>
      <div className="lesson" dangerouslySetInnerHTML={{ __html: lesson.html }} />
      {lesson.sources.length > 0 && (
        <div className="text-muted mt-4 text-label">
          Sources:{' '}
          {lesson.sources.map((s, i) => (
            <span key={s}>
              {i > 0 && ' · '}
              <a href={s} target="_blank" rel="noopener noreferrer">
                {new URL(s).hostname}
              </a>
            </span>
          ))}
        </div>
      )}
    </div>
  );
}
