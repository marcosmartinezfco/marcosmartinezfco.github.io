import { readdirSync } from 'node:fs';

import { expect, test } from '@playwright/test';

const root = 'dist/courses/quant-interviews';
const lessons = readdirSync(root, { withFileTypes: true })
	.filter((entry) => entry.isDirectory())
	.map((entry) => `/courses/quant-interviews/${entry.name}/`);

// A display formula wider than its box scrolls sideways with no cue, hiding its result; a box wider than the screen hides it too.
for (const path of lessons) {
	test(`every display formula fits its box on ${path} at 375 px`, async ({ page }) => {
		await page.setViewportSize({ width: 375, height: 800 });
		await page.goto(path);
		const wide = await page.$$eval('.katex-display', (displays) =>
			displays
				.map((el, index) => ({
					index,
					need: el.scrollWidth,
					have: el.clientWidth,
					right: Math.round(el.getBoundingClientRect().right),
				}))
				.filter(({ need, have, right }) => need > have || right > window.innerWidth),
		);
		expect(wide).toEqual([]);
	});
}
