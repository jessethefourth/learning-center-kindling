import js from '@eslint/js';
import reactHooks from 'eslint-plugin-react-hooks';
import globals from 'globals';
import tseslint from 'typescript-eslint';

export default tseslint.config(
  { ignores: ['dist', 'node_modules'] },
  js.configs.recommended,
  ...tseslint.configs.recommended,
  {
    files: ['**/*.{ts,tsx,js}'],
    languageOptions: { globals: globals.browser },
    plugins: { 'react-hooks': reactHooks },
    rules: {
      'react-hooks/rules-of-hooks': 'error',
      'react-hooks/exhaustive-deps': 'warn',
      // Security baseline #7: raw HTML injection is banned unless it's server-sanitized markdown.
      'no-restricted-syntax': [
        'error',
        {
          selector: "JSXAttribute[name.name='dangerouslySetInnerHTML']",
          message: 'Only server-sanitized markdown may use this (see docs/SECURITY.md #7).',
        },
      ],
    },
  },
  {
    // The ONE allowed exception: LessonBody renders HTML that the backend built from lesson
    // markdown with raw HTML off and then sanitized with nh3 (backend/app/services/content.py).
    files: ['src/components/LessonBody.tsx'],
    rules: { 'no-restricted-syntax': 'off' },
  },
);
