import type { RefObject } from 'react';
import { insertAt, SPANISH_CHARS } from '../lib/accents';
import { Button } from './ui';

type Props = {
  target: RefObject<HTMLInputElement | HTMLTextAreaElement | null>;
  value: string;
  onChange: (v: string) => void;
  disabled?: boolean;
};

/**
 * Buttons for á é í ó ú ñ ü ¿ ¡, so you can type Spanish without switching keyboard layouts.
 * Each one goes in at the cursor of the box it's paired with, and the cursor moves past it.
 */
export default function AccentBar({ target, value, onChange, disabled }: Props) {
  const put = (ch: string) => {
    const el = target.current;
    const { text, cursor } = insertAt(
      value,
      el?.selectionStart ?? null,
      el?.selectionEnd ?? null,
      ch,
    );
    onChange(text);
    // Put the cursor back after React has updated the box.
    requestAnimationFrame(() => {
      el?.focus();
      el?.setSelectionRange(cursor, cursor);
    });
  };
  return (
    <div role="group" aria-label="Spanish characters" className="mt-2 flex flex-wrap gap-1">
      {SPANISH_CHARS.map((ch) => (
        <Button
          key={ch}
          square
          disabled={disabled}
          // Keep focus (and the cursor position) in the text box when a button is clicked.
          onMouseDown={(e) => e.preventDefault()}
          onClick={() => put(ch)}
          aria-label={`Type ${ch}`}
        >
          {ch}
        </Button>
      ))}
    </div>
  );
}
