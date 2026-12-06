import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const pages = [
	'/',
	'/courses/quant-interviews/',
	'/courses/quant-interviews/bayes/',
	'/writing/low-carbon-trade-lessons/',
	'/all/',
	'/404.html',
];

type Violations = Awaited<ReturnType<AxeBuilder['analyze']>>['violations'];

function summarise(violations: Violations): string {
	return violations
		.map((v) => {
			const nodes = v.nodes.map((n) => `    ${n.target.join(' ')}`).join('\n');
			return `${v.id} (${v.impact ?? 'n/a'}): ${v.help}\n${nodes}\n  ${v.helpUrl}`;
		})
		.join('\n\n');
}

for (const path of pages) {
	test(`no WCAG 2.1 A/AA violations on ${path}`, async ({ page }) => {
		// Entrance animations fade text in; with motion off, axe checks the final colours, not a frame mid-fade.
		await page.emulateMedia({ reducedMotion: 'reduce' });
		await page.goto(path);
		const { violations } = await new AxeBuilder({ page })
			.withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
			.analyze();
		expect(summarise(violations)).toBe('');
	});
}
