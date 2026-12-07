import { expect, test } from '@playwright/test';

const pages = ['/courses/quant-interviews/binomial/', '/courses/quant-interviews/densities-and-uniform/'];

// The KaTeX stylesheet only stops a formula from wrapping if its class names match the renderer's.
for (const path of pages) {
	test(`inline maths is not split across lines on ${path} at 375 px`, async ({ page }) => {
		await page.setViewportSize({ width: 375, height: 800 });
		await page.goto(path);
		const split = await page.$$eval('.katex:not(.katex-display *) .base', (bases) => ({
			count: bases.length,
			split: bases.filter((base) => base.getClientRects().length > 1).map((base) => base.textContent),
		}));
		expect(split.count).toBeGreaterThan(0);
		expect(split.split).toEqual([]);
	});
}

// Scripts only shrink when the stylesheet's sizing classes match the renderer's.
for (const path of pages) {
	test(`sub- and superscripts are scaled down on ${path}`, async ({ page }) => {
		await page.goto(path);
		const ratios = await page.$$eval('.katex .msupsub', (subs) =>
			subs.map(
				(sub) =>
					parseFloat(getComputedStyle(sub.querySelector('.mord') ?? sub).fontSize) /
					parseFloat(getComputedStyle(sub.closest('.katex') ?? sub).fontSize),
			),
		);
		expect(ratios.length).toBeGreaterThan(0);
		expect(ratios.filter((ratio) => ratio > 0.95)).toEqual([]);
	});
}
