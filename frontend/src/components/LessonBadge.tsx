/** A small tag saying whether a topic has a lesson to study yet. */
export default function LessonBadge({ ready }: { ready: boolean }) {
  return ready ? (
    <span className="rounded bg-green-600/10 px-1.5 py-0.5 text-xs text-green-800 dark:text-green-300">
      Lesson ready
    </span>
  ) : (
    <span className="rounded bg-neutral-200 px-1.5 py-0.5 text-xs text-neutral-600 dark:bg-neutral-800 dark:text-neutral-400">
      No lesson yet
    </span>
  );
}
