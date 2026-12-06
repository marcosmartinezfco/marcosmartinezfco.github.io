import { describe, expect, it } from 'vitest';

import { standardDeviation } from './gaussian';
import { equityPaths, quantile, sharpeRatios, zeroEdgeYears } from './luck-band';

describe('luck band', () => {
	const ratios = sharpeRatios(zeroEdgeYears(9, 1000, 0.01));

	it('spreads the one-year Sharpe ratio of a zero-edge strategy by about 1', () => {
		expect(Math.abs(standardDeviation(ratios) - 1)).toBeLessThan(0.08);
	});

	it('puts 90% of zero-edge strategies within about 1.65 of zero', () => {
		expect(Math.abs(quantile(ratios, 0.95) - 1.645)).toBeLessThan(0.25);
		expect(Math.abs(quantile(ratios, 0.05) + 1.645)).toBeLessThan(0.25);
	});

	it('interpolates quantiles', () => {
		expect(quantile([0, 10], 0.25)).toBe(2.5);
		expect(quantile([3, 1, 2], 0.5)).toBe(2);
	});

	it('draws one profit path per year', () => {
		const paths = equityPaths(zeroEdgeYears(1, 3, 0.01));
		expect(paths).toHaveLength(3);
		expect(paths[0]).toHaveLength(365);
	});
});
