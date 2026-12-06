import { defineConfig } from '@playwright/test';

const port = '4322';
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
