import { describe, expect, it } from 'vitest';

/**
 * The CLAUDE.md "Design rules", checked automatically: screens and components use tokens and
 * shared components, never raw colors or off-scale spacing. Data colors (one per field or
 * factor) live in src/lib, which is allowed to hold hex values.
 */
const files = import.meta.glob<string>('../src/{pages,components}/**/*.tsx', {
  query: '?raw',
  import: 'default',
  eager: true,
});

const SCALE = new Set(['0', '1', '2', '3', '4', '6', '8', '10']); // 0-40px in 4px steps
const RULES: [string, RegExp][] = [
  ['raw hex color', /#[0-9a-fA-F]{3,8}\b/g],
  [
    'Tailwind palette color (use a token)',
    /\b(?:neutral|gray|slate|zinc|stone|red|green|blue|indigo|violet|purple|pink|orange|amber|yellow|emerald|teal|sky)-\d{2,3}\b/g,
  ],
  ['dark: variant (tokens handle themes)', /\bdark:/g],
  ['arbitrary color value', /\b(?:bg|text|border|outline|fill|stroke)-\[#/g],
  ['rgb()/hsl() color', /\b(?:rgba?|hsla?)\(/g],
];

function offScaleSpacing(src: string): string[] {
  const bad: string[] = [];
  const re =
    /(?<![\w-])-?(?:p|px|py|pt|pr|pb|pl|m|mx|my|mt|mr|mb|ml|gap|gap-x|gap-y|space-x|space-y)-(\d+(?:\.\d+)?)(?![\w.])/g;
  for (const m of src.matchAll(re)) if (!SCALE.has(m[1])) bad.push(m[0]);
  return bad;
}

describe('design rules', () => {
  it('finds the files it is meant to check', () => {
    expect(Object.keys(files).length).toBeGreaterThan(20);
  });

  it.each(Object.entries(files))('%s uses tokens only', (path, src) => {
    const problems: string[] = [];
    for (const [what, re] of RULES) {
      for (const m of src.matchAll(re)) problems.push(`${what}: ${m[0]}`);
    }
    for (const s of offScaleSpacing(src))
      problems.push(`spacing off the 4/8/12/16/24/32/40 scale: ${s}`);
    expect(problems, path).toEqual([]);
  });
});
