import { describe, expect, it } from 'vitest';
import tokensCss from '../src/styles/tokens.css?raw';
import { contrastRatio, parseTokens } from '../src/lib/contrast';

const t = parseTokens(tokensCss);

// Every text color on every background it can appear on (docs/DESIGN.md, "Contrast").
const TEXT = ['text', 'text-muted', 'accent', 'accent-text', 'bridge', 'bridge-text', 'danger'];
const BACKGROUNDS = ['bg', 'surface', 'surface-raised'];

describe('design tokens', () => {
  it('defines every role the design calls for', () => {
    for (const name of [...TEXT, ...BACKGROUNDS, 'border', 'on-accent']) {
      expect(t[name], `--${name}`).toMatch(/^#[0-9a-f]{6}$/i);
    }
  });

  it.each(TEXT.flatMap((fg) => BACKGROUNDS.map((bg) => [fg, bg])))(
    '--%s on --%s reaches 4.5:1 (WCAG AA body text)',
    (fg, bg) => {
      expect(contrastRatio(t[fg], t[bg])).toBeGreaterThanOrEqual(4.5);
    },
  );

  it('keeps text on a filled accent button readable', () => {
    expect(contrastRatio(t['on-accent'], t.accent)).toBeGreaterThanOrEqual(4.5);
  });

  it('makes the focus ring stand out from cards and borders (3:1 for UI parts)', () => {
    for (const bg of ['bg', 'surface', 'surface-raised', 'border']) {
      expect(contrastRatio(t.accent, t[bg])).toBeGreaterThanOrEqual(3);
    }
  });
});

describe('contrast math', () => {
  it('matches the known extremes', () => {
    expect(contrastRatio('#000000', '#ffffff')).toBeCloseTo(21, 5);
    expect(contrastRatio('#777777', '#777777')).toBe(1);
  });
});
