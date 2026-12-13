import { Tag } from './ui';

/** A small tag saying whether a topic has a lesson to study yet. */
export default function LessonBadge({ ready }: { ready: boolean }) {
  return ready ? <Tag>lesson ready</Tag> : <Tag tone="muted">no lesson yet</Tag>;
}
