import type { AnswerValue, PublicQuestion } from '../api/types';

type Props = {
  question: PublicQuestion;
  value: AnswerValue | undefined;
  onChange: (v: AnswerValue) => void;
  disabled?: boolean;
};

/** The answer control for one question: radio buttons, a text box, or an orderable list. */
export default function QuestionInput({ question, value, onChange, disabled }: Props) {
  if (question.kind === 'multiple_choice') {
    return (
      <fieldset className="space-y-1" disabled={disabled}>
        {question.choices.map((c) => (
          <label key={c} className="flex items-start gap-2 text-sm">
            <input
              type="radio"
              name={`q-${question.id}`}
              checked={value === c}
              onChange={() => onChange(c)}
              className="mt-1"
            />
            {c}
          </label>
        ))}
      </fieldset>
    );
  }
  if (question.kind === 'short_answer') {
    return (
      <input
        type="text"
        maxLength={500}
        disabled={disabled}
        className="w-full rounded border border-neutral-300 bg-transparent p-1 text-sm dark:border-neutral-700"
        value={typeof value === 'string' ? value : ''}
        onChange={(e) => onChange(e.target.value)}
        placeholder="Your answer"
      />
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
    <ol className="space-y-1 text-sm">
      {items.map((item, i) => (
        <li key={item} className="flex items-center gap-2">
          <span className="w-5 text-right text-neutral-500">{i + 1}.</span>
          <span className="flex-1 rounded border border-neutral-300 px-2 py-0.5 dark:border-neutral-700">
            {item}
          </span>
          <button
            type="button"
            disabled={disabled || i === 0}
            onClick={() => move(i, -1)}
            aria-label={`Move ${item} up`}
            className="px-1 disabled:opacity-30"
          >
            ↑
          </button>
          <button
            type="button"
            disabled={disabled || i === items.length - 1}
            onClick={() => move(i, 1)}
            aria-label={`Move ${item} down`}
            className="px-1 disabled:opacity-30"
          >
            ↓
          </button>
        </li>
      ))}
    </ol>
  );
}

export function formatAnswer(a: AnswerValue): string {
  return Array.isArray(a) ? a.join(' → ') : a;
}
