import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const pages = [
	'/',
	'/courses/quant-interviews/',
	'/courses/quant-interviews/conditioning/',
	'/courses/quant-interviews/bayes/',
	'/courses/quant-interviews/conditioning-traps/',
	'/courses/quant-interviews/counting/',
	'/courses/quant-interviews/probability/',
	'/courses/quant-interviews/inclusion-exclusion/',
	'/courses/quant-interviews/joint-distributions/',
	'/courses/quant-interviews/covariance-and-portfolios/',
	'/courses/quant-interviews/multinomial-counts/',
	'/courses/quant-interviews/bivariate-normal/',
	'/courses/quant-interviews/expected-value/',
	'/courses/quant-interviews/indicators/',
	'/courses/quant-interviews/waiting-times/',
	'/courses/quant-interviews/densities-and-uniform/',
	'/courses/quant-interviews/iid-symmetry/',
	'/courses/quant-interviews/exponential-and-waiting/',
	'/courses/quant-interviews/normal-distribution/',
	'/courses/quant-interviews/variance/',
	'/courses/quant-interviews/moments-and-tails/',
	'/courses/quant-interviews/sample-moments/',
	'/courses/quant-interviews/random-variables/',
	'/courses/quant-interviews/binomial/',
	'/courses/quant-interviews/hypergeometric/',
	'/courses/quant-interviews/markov-chains/',
	'/courses/quant-interviews/stationary-distributions/',
	'/courses/quant-interviews/random-walks-and-ruin/',
	'/courses/quant-interviews/ch11-drill/',
	'/courses/quant-interviews/change-of-variables/',
	'/courses/quant-interviews/sums-and-convolutions/',
	'/courses/quant-interviews/gamma-and-beta/',
	'/courses/quant-interviews/order-statistics/',
	'/courses/quant-interviews/ch08-drill/',
	'/courses/quant-interviews/conditional-expectation/',
	'/courses/quant-interviews/random-sums/',
	'/courses/quant-interviews/fair-games/',
	'/courses/quant-interviews/ch09-drill/',
	'/courses/quant-interviews/markov-and-chebyshev/',
	'/courses/quant-interviews/jensen-and-cauchy-schwarz/',
	'/courses/quant-interviews/law-of-large-numbers/',
	'/courses/quant-interviews/central-limit-theorem/',
	'/courses/quant-interviews/price-a-dice-game/',
	'/courses/quant-interviews/ch12-drill/',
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

// Narrow viewports are where long formulas overflow their boxes.
const viewports = [
	{ width: 1280, height: 720 },
	{ width: 768, height: 1024 },
];

for (const path of pages.flatMap((page) => viewports.map((viewport) => ({ page, viewport })))) {
	test(`no WCAG 2.1 A/AA violations on ${path.page} at ${String(path.viewport.width)} px`, async ({
		page,
	}) => {
		await page.setViewportSize(path.viewport);
		// Entrance animations fade text in; with motion off, axe checks the final colours, not a frame mid-fade.
		await page.emulateMedia({ reducedMotion: 'reduce' });
		await page.goto(path.page);
		const { violations } = await new AxeBuilder({ page })
			.withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
			.analyze();
		expect(summarise(violations)).toBe('');
	});
}
