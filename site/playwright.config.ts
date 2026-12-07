import { defineConfig } from '@playwright/test';

// Set A11Y_PORT so a run never reuses another checkout's server on the default port.
const port = process.env.A11Y_PORT ?? '4322';
const ci = 'CI' in process.env;

export default defineConfig({
	testDir: 'tests',
	// Not *.spec.ts: vitest would pick those up.
	testMatch: '*.a11y.ts',
	use: {
		baseURL: `http://localhost:${port}`,
		// Locally use the system Chrome; CI installs Playwright's chromium.
		channel: ci ? undefined : 'chrome',
	},
	webServer: {
		command: `pnpm astro preview --ignore-lock --port ${port}`,
		url: `http://localhost:${port}`,
		reuseExistingServer: !ci,
	},
});
