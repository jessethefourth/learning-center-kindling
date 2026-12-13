import { useRef } from 'react';
import type { AnswerValue, PublicQuestion } from '../api/types';
import AccentBar from './AccentBar';
import { Button, Input } from './ui';

type Props = {
  question: PublicQuestion;
  value: AnswerValue | undefined;
  onChange: (v: AnswerValue) => void;
  disabled?: boolean;
  accents?: boolean; // show the Spanish character buttons under a typed answer
};

/** The answer control for one question: radio buttons, a text box, or an orderable list. */
export default function QuestionInput({ question, value, onChange, disabled, accents }: Props) {
  const box = useRef<HTMLInputElement>(null);
  if (question.kind === 'multiple_choice') {
    return (
      <fieldset className="space-y-1" disabled={disabled}>
        {question.choices.map((c) => (
          <label
            key={c}
            className="rounded-button hover:bg-surface-raised flex min-h-11 cursor-pointer items-center gap-3 px-2 transition-colors"
          >
            <input
              type="radio"
              name={`q-${question.id}`}
              checked={value === c}
              onChange={() => onChange(c)}
            />
            <span className="min-w-0 flex-1">{c}</span>
          </label>
        ))}
      </fieldset>
    );
  }
  if (question.kind === 'short_answer') {
    const text = typeof value === 'string' ? value : '';
    return (
      <>
        <Input
          ref={box}
          type="text"
          maxLength={500}
          disabled={disabled}
          className="w-full"
          value={text}
          onChange={(e) => onChange(e.target.value)}
          placeholder="Your answer"
          aria-label="Your answer"
        />
        {accents && <AccentBar target={box} value={text} onChange={onChange} disabled={disabled} />}
      </>
    );
  }
  // order: start from the shuffled list and move items up or down
  const items = Array.isArray(value) ? value : question.choices;
  const move = (i: number, d: -1 | 1) => {
    const next = [...items];
    [next[i], next[i + d]] = [next[i + d], next[i]];
    onChange(next);
  };
  return (
    <ol className="space-y-2">
      {items.map((item, i) => (
        <li key={item} className="flex items-center gap-2">
          <span className="text-muted w-6 text-right font-mono">{i + 1}</span>
          <span className="rounded-button border-border bg-surface-raised flex min-h-11 min-w-0 flex-1 items-center border px-3">
            {item}
          </span>
          <Button
            square
            disabled={disabled || i === 0}
            onClick={() => move(i, -1)}
            aria-label={`Move ${item} up`}
          >
            ↑
          </Button>
          <Button
            square
            disabled={disabled || i === items.length - 1}
            onClick={() => move(i, 1)}
            aria-label={`Move ${item} down`}
          >
            ↓
          </Button>
        </li>
      ))}
    </ol>
  );
}

export function formatAnswer(a: AnswerValue): string {
  return Array.isArray(a) ? a.join(' → ') : a;
}
