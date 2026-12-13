import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import { defineConfig } from 'vitest/config';

// Security baseline #1: the dev server listens on this machine only (127.0.0.1), never 0.0.0.0.
export const DEV_HOST = '127.0.0.1';
export const DEV_PORT = 5173;
const API_TARGET = 'http://127.0.0.1:8000';

export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: {
    host: DEV_HOST,
    port: DEV_PORT,
    strictPort: true, // fail instead of silently picking another port
    // Requests to /api go to the backend, so the browser only ever talks to one origin (no CORS needed).
    proxy: { '/api': { target: API_TARGET } },
  },
  preview: { host: DEV_HOST, port: 4173, strictPort: true },
  test: {
    include: ['tests/**/*.test.ts', 'tests/**/*.test.tsx'],
    // Vitest skips CSS by default; tests/tokens.test.ts reads the tokens file's text.
    css: { include: [/tokens\.css/] },
  },
});
