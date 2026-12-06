import { describe, expect, it } from 'vitest';

import {
	likelihoodInterval,
	likelihoodView,
	logLikelihood,
	relativeLikelihood,
	standardError,
} from './likelihood';

describe('likelihood of a coin', () => {
	it('peaks at heads / flips', () => {
		const best = Array.from({ length: 999 }, (_, i) => (i + 1) / 1000).reduce((a, b) =>
			logLikelihood(a, 7, 10) >= logLikelihood(b, 7, 10) ? a : b,
		);
		expect(best).toBeCloseTo(0.7, 3);
		expect(relativeLikelihood(0.7, 7, 10)).toBeCloseTo(1, 12);
	});

	it('has a standard error of 0.145 for 7 heads in 10', () => {
		expect(standardError(7, 10)).toBeCloseTo(0.1449, 4);
	});

	it('has a 95% likelihood interval of about 0.39 to 0.92 for 7 in 10', () => {
		const [low, high] = likelihoodInterval(7, 10);
		expect(low).toBeCloseTo(0.39, 2);
		expect(high).toBeCloseTo(0.915, 2);
	});

	it('narrows as data arrive: ten times the flips, about a third of the width', () => {
		const small = likelihoodInterval(7, 10);
		const large = likelihoodInterval(70, 100);
		const ratio = (small[1] - small[0]) / (large[1] - large[0]);
		expect(ratio).toBeGreaterThan(2.9);
		expect(ratio).toBeLessThan(3.4);
	});

	it('draws a view whose peak sits at 70% of the way', () => {
		const view = likelihoodView(100);
		expect(view.heads).toBe(70);
		expect(view.peakX).toBeCloseTo(8 + 0.7 * 88, 8);
	});
});
